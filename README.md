FinTech Intelligence & Risk Analytics
===================================

This repository contains a Streamlit-based dashboard that aggregates multiple FinTech intelligence modules: fraud detection, AML checks, market analysis, UPI growth forecasting, and more.

Quick highlights

- Single-file entrypoint: `app.py` (Streamlit app)
- Modules live in the `modules/` directory (each module exposes a `run()` function)

Getting started

1. Create a virtual environment and activate it (recommended):

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
streamlit run app.py
```

Development notes

- The UI is implemented with Streamlit. Each module in `modules/` should expose a `run()` function that renders its page.
- Basic formatting and linting configuration is provided in `pyproject.toml`.

Tests

Run the simple smoke tests with pytest:

```bash
pytest -q
```

If you want help adding CI, packaging, or richer tests, tell me what you'd like next.
