# CLAUDE.md

## Project

Mission Control is a made-up spacecraft dashboard built with Python and Streamlit.

## Run the app

Install dependencies and start the dashboard:

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Run the tests

```bash
python -m pytest
```

## Folder layout

- `app.py`: Streamlit dashboard entry point.
- `mission/`: application modules, including telemetry loading and health-status logic.
- `data/`: telemetry CSV data.
- `pages/`: optional additional Streamlit pages.
- `tests/`: automated tests.
- `training/`: team task instructions and session materials.
- `requirements.txt`: Python dependencies.

## Data rules

Never invent telemetry. Use only telemetry supplied in the repository or explicitly provided by the user.
