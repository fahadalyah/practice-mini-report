# Mission Control

An interactive space-mission dashboard built with Python and [Streamlit](https://streamlit.io). Pick a mission, scrub through the days, and watch fuel, oxygen and power. All data is made up.

## Run it

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

A browser tab opens. If Streamlit asks for an email on first run, press Enter to skip.

## Glossary

- **Telemetry**: the readings a spacecraft sends back to Earth. Here, three numbers per mission per day: fuel (%), oxygen (%) and power (kW), stored in `data/telemetry.csv`.
- **OK / WARN / CRITICAL**: the health status of a day, set in `mission/health.py`.
  - `WARN`: any reading is below its warning limit (fuel < 30%, oxygen < 40%, power < 4 kW).
  - `CRITICAL`: any reading is below its critical limit (fuel < 15%, oxygen < 20%, power < 2 kW). This takes priority over `WARN`.
  - `OK`: every reading is at or above the warning limits.
- **Mission day**: the number of days since a mission launched (one row of telemetry per day). The dashboard's day slider scrubs through these.

## How it works

- `data/telemetry.csv`: one row per mission per day (fuel %, oxygen %, power kW).
- `mission/health.py`: decides if a day is `OK`, `WARN` or `CRITICAL`.
- `mission/data.py`: loads the CSV and adds the status column.
- `app.py`: the dashboard (sidebar controls, metrics, chart, systems-check button).
- `pages/`: any `.py` file added here becomes a new page in the sidebar.

## Training

- `training/tasks/`: one task file per person for the 30-minute session (start here).
- `training/Mission-Control-30min.pptx`: the 30-minute session slides.
- `training/TEAM_TASKS.md`: the five team tasks for the 60-minute session.
- `training/HANDOUT.md`: participant checklist and cheat sheet.
- `training/FACILITATOR.md`: the 60-minute session plan.
