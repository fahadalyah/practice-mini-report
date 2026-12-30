# Mission Control

An interactive space-mission dashboard built with Python and [Streamlit](https://streamlit.io). Pick a mission, scrub through the days, and watch fuel, oxygen and power. All data is made up.

## Run it

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

A browser tab opens. If Streamlit asks for an email on first run, press Enter to skip.

## Pages

- `app.py`: the main dashboard.
- `pages/1_Alerts.py`: lists every WARN or CRITICAL day for all missions, with a mission filter.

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
