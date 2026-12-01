# Proyecto de automatización

- Stack: Python, pytest, playwright (API síncrona), pytest-playwright
- Page Object Model: un archivo por página en `pages/`, clases `XxxPage`
- Tests en `tests/`, archivos `test_*.py`, funciones `test_*`
- Locators: preferir `get_by_role`, `get_by_label`, `get_by_test_id`; evitar XPath
- Sin `time.sleep`; usar auto-waiting y `expect()`
- Credenciales y URLs solo desde `.env` (python-dotenv), nunca en el código
- Cada test debe ser independiente
- No usar datos reales (PII/PHI) en tests ni capturas; solo datos sintéticos

## Comandos
- Todos los tests: `pytest`
- Smoke: `pytest -m smoke`
- Con navegador visible: `pytest --headed`
- Traza en fallos: `pytest --tracing retain-on-failure`
- Entorno (Git Bash): `source .venv/Scripts/activate`
