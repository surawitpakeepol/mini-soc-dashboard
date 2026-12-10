
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Mini SOC Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# Dashboard title
st.title("🛡️ ________")
st.caption("LANL Authentication Security Monitoring")

# Load detection alerts
ALERT_FILE = Path("data/processed/brute_force_alerts.csv")

if not ALERT_FILE.exists():
    st.error("Alert file not found. Please run detection first.")
    st.stop()

alerts = pd.read_csv(ALERT_FILE)

# Summary metrics
st.subheader("Security Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Alerts", len(alerts))
col2.metric(
    "High Severity",
    len(alerts[alerts["severity"] == "High"])
)
col3.metric(
    "Unique Users",
    alerts["source_user"].nunique()
)

st.divider()

# Alert chart
st.subheader("Failed Login Attempts by User")

if not alerts.empty:
    chart = px.bar(
        alerts,
        x="source_user",
        y="failed_attempts",
        color="severity",
        title="Possible Brute Force Alerts",
        labels={
            "source_user": "Source User",
            "failed_attempts": "Failed Attempts",
            "severity": "Severity"
        },
        color_discrete_map={
            "Critical": "#7F0000",
            "High": "#FF4B4B",
            "Medium": "#FFA500",
            "Low": "#00CC96"
        }
    )

    

    st.plotly_chart(chart, use_container_width=True)

    # Alert table
    st.subheader("Security Alerts")

    st.dataframe(
        alerts,
        use_container_width=True,
        hide_index=True
    )
else:
    st.success("No suspicious login activity detected.")

st.caption("Data source: LANL Authentication Dataset")
