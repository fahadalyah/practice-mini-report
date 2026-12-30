"""Alerts: every WARN or CRITICAL day, for all missions."""
import streamlit as st

from mission.data import load_telemetry

st.set_page_config(page_title="Alerts", page_icon="🚨", layout="wide")
st.title("🚨 Alerts")
st.caption("Every WARN or CRITICAL day. All data is made up.")

df = load_telemetry()
alerts = df[df["status"].isin(["WARN", "CRITICAL"])]

with st.sidebar:
    st.header("Filter")
    missions = sorted(df["mission"].unique())
    chosen = st.multiselect("Mission", missions, default=missions)

alerts = alerts[alerts["mission"].isin(chosen)].sort_values(["mission", "day"])

cols = st.columns(3)
cols[0].metric("Alert days", len(alerts))
cols[1].metric("WARN", int((alerts["status"] == "WARN").sum()))
cols[2].metric("CRITICAL", int((alerts["status"] == "CRITICAL").sum()))

if alerts.empty:
    st.success("No alerts for the selected missions.")
else:
    st.dataframe(
        alerts[["mission", "day", "status", "fuel_pct", "oxygen_pct", "power_kw"]],
        hide_index=True,
        use_container_width=True,
    )
