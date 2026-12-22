# Calculator CI Tests

Учебный проект для лабораторной работы № 9 по интеграции автотестов в CI/CD.

## Состав
- `calculator.py` — тестируемый класс Calculator.
- `tests/test_calculator.py` — 37 параметризованных тестов.
- `.github/workflows/run-tests.yml` — конфигурация GitHub Actions.
- `requirements.txt` — зависимости pytest и pytest-html.

## Локальный запуск
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -v --html=report.html --self-contained-html
```

## GitHub Actions
Workflow автоматически запускается при `push` и `pull_request`; его также можно запустить вручную через `workflow_dispatch`. После публикации откройте вкладку Actions и проверьте запуск `Automated Unit Tests`. HTML-отчёт будет приложен в Artifacts.
.
