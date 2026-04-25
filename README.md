# Erster-Test-mit-Claude

Mini-App zum Erfassen von Skill-Profilen (Funktionstest).

## Tech-Stack
- Python + FastAPI
- Jinja2 Templates
- SQLite (lokale Datei `skills.db`, wird beim Start automatisch angelegt)

## Installation
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Starten
```bash
uvicorn main:app --reload
```

Dann im Browser öffnen:
- `http://127.0.0.1:8000/` — Formular zum Erfassen eines Profils
- `http://127.0.0.1:8000/admin` — Übersicht aller erfassten Einträge

## Felder
- Name
- Aktuelle Rolle
- Ausbildung / Zertifikate
- Interessen
- Gewünschte Zukunftsrolle
