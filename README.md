# AI Test Automation Chatbot (Scaffold)

This repository is a scaffold for a full-stack AI-powered Test Automation Chatbot.

Sections:
- `backend/` — FastAPI + LangChain + ChromaDB scaffold
- `frontend/` — Vite + React + Tailwind basic chat UI
- `automation/` — Playwright + Pytest test framework scaffold (POM)

Quick start (development):

Backend
```
cd backend
python -m venv .venv
source .venv/Scripts/activate    # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
copy .env.example .env           # Windows copy command
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Frontend
```
cd frontend
npm install
npm run dev
```

Automation
```
cd automation
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
playwright install
pytest -n auto --html=report.html
```

See each folder for more details and configuration examples.
