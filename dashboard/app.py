import streamlit as st
import pandas as pd
import sqlite3
import time

st.set_page_config(
    page_title="SmartPoly Dashboard",
    page_icon="🌱",
    layout="wide"
)

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_NAME = BASE_DIR / "smartpoly.db"
st.title("🌱 SmartPoly")
st.subheader("Polyhouse Environmental Monitoring System")

# Refresh option
auto_refresh = st.sidebar.checkbox("Auto Refresh", value=True)
refresh_time = st.sidebar.selectbox(
    "Refresh interval",
    [2, 5, 10],
    index=1
)

# Read database
def get_data():
    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql_query(
        "SELECT * FROM sensor_readings ORDER BY id DESC",
        conn
    )

    conn.close()
    return df


df = get_data()

if df.empty:
    st.warning("No sensor readings available. Start the receiver first.")

else:
    latest = df.iloc[0]

    # Latest readings
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "🌡️ Temperature",
        f"{latest['temperature']} °C"
    )

    col2.metric(
        "💧 Humidity",
        f"{latest['humidity']} %"
    )

    col3.metric(
        "☀️ Light Intensity",
        f"{latest['light']} lux (simulated)"
    )

    st.divider()

    # Preliminary demo alert
    st.subheader("Environmental Status")

    if latest["temperature"] >= 35:
        st.error("⚠️ High temperature alert!")
    else:
        st.success("✅ Temperature below demo alert threshold.")

    # Temperature chart
    st.subheader("Temperature Monitoring")

    chart_data = df.sort_values("id")
    st.line_chart(
        chart_data.set_index("timestamp")["temperature"]
    )

    # Humidity chart
    st.subheader("Humidity Monitoring")

    st.line_chart(
        chart_data.set_index("timestamp")["humidity"]
    )

    # Light chart
    st.subheader("Light Intensity Monitoring")

    st.line_chart(
        chart_data.set_index("timestamp")["light"]
    )

    # Data table
    st.subheader("Recent Sensor Readings")

    st.dataframe(
        df.head(20),
        use_container_width=True
    )

    st.caption(f"Total readings stored: {len(df)}")

if auto_refresh:
    time.sleep(refresh_time)
    st.rerun()