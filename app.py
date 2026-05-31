import os
import base64
import json
from pathlib import Path

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
import anthropic

app = FastAPI()
client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp", "image/gif"}
MAX_SIZE_BYTES = 10 * 1024 * 1024  # 10 MB

PROMPT = """Analizá esta imagen de una botella o etiqueta de vino.
Respondé ÚNICAMENTE con un objeto JSON válido, sin texto adicional, con esta estructura exacta:

{
  "nombre": "nombre completo del vino",
  "bodega": "nombre de la bodega o productor",
  "cepa": "variedad/es de uva",
  "cosecha": "año (o 'No visible' si no se ve)",
  "region": "región y país de origen",
  "perfil": "descripción del perfil de sabor: frutas, especias, cuerpo, taninos, acidez, finish",
  "maridaje": ["sugerencia 1", "sugerencia 2", "sugerencia 3"],
  "precio_usd": "rango en dólares (ej: $15–$25)",
  "precio_ars": "rango en pesos argentinos aproximado",
  "puntuacion": "puntuación estimada sobre 100 (ej: 88/100) o 'No disponible'",
  "confianza": "Alta / Media / Baja (qué tan seguro estás de la identificación)",
  "notas": "cualquier observación adicional relevante"
}

Si la etiqueta no es legible o la imagen no muestra un vino, igualmente devolvé JSON válido con los campos que puedas completar y explicá en 'notas'."""


@app.get("/", response_class=HTMLResponse)
async def index():
    return Path("templates/index.html").read_text(encoding="utf-8")


@app.post("/analyze")
async def analyze_wine(file: UploadFile = File(...)):
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail="Formato no soportado. Usá JPG, PNG o WebP.")

    contents = await file.read()
    if len(contents) > MAX_SIZE_BYTES:
        raise HTTPException(status_code=400, detail="La imagen supera el límite de 10 MB.")

    image_data = base64.standard_b64encode(contents).decode("utf-8")

    message = client.messages.create(
        model="claude-opus-4-8",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": file.content_type,
                            "data": image_data,
                        },
                    },
                    {"type": "text", "text": PROMPT},
                ],
            }
        ],
    )

    raw = message.content[0].text.strip()
    # Strip markdown code fences if Claude wraps the JSON
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return JSONResponse({"error": "No se pudo parsear la respuesta.", "raw": raw}, status_code=500)

    return JSONResponse(data)
