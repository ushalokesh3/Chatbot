Automation framework scaffold using Playwright + Pytest.

Setup
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install
pytest -n auto --html=report.html
```

Notes:
- Tests use Page Object Model in `pages/`.
- Configure `BASE_URL` env var to point to target application.
