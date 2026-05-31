# CLAUDE.md

This file provides guidance to AI assistants (Claude Code and others) working in this repository.

---

## Repository Overview

**Repository:** Matibrno1/Repositorio-Matias  
**Owner:** Matias (mgarcia@plavicon.com)  
**Status:** Freshly initialized — no source code has been added yet.

This repository was created as an empty project. Once the first commit with source code is added, this file should be updated to reflect the actual stack, structure, and conventions.

---

## Branch Strategy

| Branch | Purpose |
|--------|---------|
| `main` | Stable production-ready code |
| `claude/<description>` | AI-assisted feature/task branches |
| `feature/<description>` | Human-led feature branches |
| `fix/<description>` | Bug fix branches |

**Rule:** Never push directly to `main`. All changes go through a branch and PR.

---

## Development Workflow

### Starting a New Task
1. Pull the latest `main`: `git pull origin main`
2. Create a branch: `git checkout -b feature/<short-description>`
3. Make changes, commit often with clear messages
4. Push and open a PR against `main`

### Commit Message Style
Use the imperative mood and keep the subject line under 72 characters:
```
Add user authentication module
Fix null pointer in payment processor
Refactor database connection pool
```

Avoid vague messages like "fix stuff", "WIP", or "update".

### Pull Requests
- Title should mirror the commit style (imperative, concise)
- Body should explain **why**, not just what
- Link related issues when applicable
- Keep PRs focused — one concern per PR

---

## AI Assistant Guidelines

### What to do
- Read existing code before making changes to understand patterns in use
- Prefer editing existing files over creating new ones
- Match the code style already present in the file being edited
- Write minimal, targeted changes — avoid scope creep
- Ask before deleting files, force-pushing, or modifying CI/CD pipelines

### What to avoid
- Do not add comments that explain *what* the code does — only add comments for non-obvious *why*
- Do not introduce abstractions or refactors beyond what the task requires
- Do not add error handling for scenarios that cannot realistically occur
- Do not create documentation files unless explicitly requested
- Do not push to `main` directly

### When the codebase grows
Update this file to add:
- **Tech stack** (language, frameworks, runtime versions)
- **Project structure** (directory map with purpose of each folder)
- **Environment setup** (how to install dependencies, required env vars)
- **Running the app** (dev server command, build command)
- **Running tests** (test command, how to run a single test)
- **Linting / formatting** (tools used, how to run them)
- **Key conventions** (naming, file organization, patterns used)

---

## Environment Setup (Template — fill in when stack is defined)

```bash
# Install dependencies
# e.g.: npm install / pip install -r requirements.txt / bundle install

# Copy environment variables
# cp .env.example .env

# Start development server
# e.g.: npm run dev / python manage.py runserver

# Run tests
# e.g.: npm test / pytest / rspec

# Run linter
# e.g.: npm run lint / ruff check . / rubocop
```

---

## Security Notes

- Never commit secrets, API keys, or credentials — use environment variables
- Add `.env` to `.gitignore` before the first commit
- Review `.gitignore` before `git add .` to avoid accidental exposure

---

*Last updated: 2026-05-31. Update this file whenever the stack, structure, or conventions change.*
