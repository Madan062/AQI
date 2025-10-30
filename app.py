import streamlit as st
import pandas as pd
import plotly.express as px
from db import get_latest, get_all, init_db
from streamlit_autorefresh import st_autorefresh

# ✅ Ensure DB & Table exist
init_db()

st.set_page_config(page_title="AQI Dashboard", layout="wide")

# ✅ Sidebar Refresh Settings
st.sidebar.title("⚙️ Settings")
refresh_seconds = st.sidebar.slider("⏱ Auto Refresh Interval (seconds)", 3, 30, 5)

# ✅ Auto Refresh
st_autorefresh(interval=refresh_seconds * 1000, key="refresh_timer")

st.sidebar.title("📌 Navigation")
choice = st.sidebar.radio("Select View", ["Current Data", "Stored Data"])

# ✅ Load DB Data
rows = get_all()
df = pd.DataFrame(rows, columns=["ID", "Timestamp", "MQ135", "Temperature", "Humidity"]) if rows else pd.DataFrame()

# ---------------- CURRENT DATA ----------------
if choice == "Current Data":
    st.title("🟢 Live AQI Monitoring Dashboard")

    latest = get_latest()

    if latest:
        _, timestamp, mq, temp, hum = latest[0]

        # ✅ AQI Calculation
        aqi = max(min(int(mq * 1.2), 500), 0)  # 🔥 Improved mapping scale

        # ✅ AQI Status Color Mapping
        if aqi <= 50:
            status, color = "Good 😊", "🟢"
        elif aqi <= 100:
            status, color = "Moderate 🙂", "🟡"
        elif aqi <= 150:
            status, color = "Unhealthy for Sensitive 😐", "🟠"
        elif aqi <= 200:
            status, color = "Unhealthy 😷", "🔴"
        elif aqi <= 300:
            status, color = "Very Unhealthy 🤢", "🟣"
        else:
            status, color = "Hazardous ☠️", "⚫"

        col1, col2, col3 = st.columns(3)
        col1.metric("AQI Index", f"{aqi}", status)
        col2.metric("🌡 Temperature (°C)", f"{float(temp):.1f}")
        col3.metric("💧 Humidity (%)", f"{float(hum):.1f}")

        st.markdown(f"**Last Updated:** ⏱ {timestamp}")

        # ✅ AQI Trend Line Chart
        if not df.empty:
            df["AQI"] = df["MQ135"].apply(lambda x: max(min(int(x * 1.2), 500), 0))
            fig = px.line(
                df.tail(50),
                x="Timestamp",
                y="AQI",
                markers=True,
                title="📈 AQI Trend - Last 50 Records"
            )
            fig.update_layout(hovermode="x unified")
            st.plotly_chart(fig, use_container_width=True)

    else:
        st.warning("⚠️ No data received yet. Waiting for ESP32 updates...")

# ---------------- STORED DATA ----------------
elif choice == "Stored Data":
    st.title("📁 Stored Historical Data")

    if not df.empty:
        df["Timestamp"] = pd.to_datetime(df["Timestamp"])
        st.dataframe(df.tail(200), use_container_width=True, height=450)

        df["AQI"] = df["MQ135"].apply(lambda x: max(min(int(x * 1.2), 500), 0))

        fig2 = px.line(
            df,
            x="Timestamp",
            y=["AQI", "Temperature", "Humidity"],
            markers=True,
            title="📊 Environmental Data Over Time"
        )
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("ℹ️ Database is currently empty.")

# ✅ Footer
st.markdown(
    "<center><hr>Developed with ❤️ for Real-Time AQI Monitoring</center>",
    unsafe_allow_html=True
)
