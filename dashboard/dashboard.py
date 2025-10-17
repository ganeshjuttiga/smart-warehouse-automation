import streamlit as st
import requests
import time

st.set_page_config(page_title="Smart Warehouse Dashboard", layout="centered")
st.title("📦 Smart Warehouse Environment Monitor")

placeholder = st.empty()

while True:
    try:
        res = requests.get("http://backend:8000/latest")
        data = res.json()
        if "temperature" in data:
            with placeholder.container():
                st.metric(label="Temperature 🌡️", value=f"{data['temperature']} °C")
                st.metric(label="Humidity 💧", value=f"{data['humidity']} %")
                st.write(f"⏱️ Last Updated: {data['timestamp']}")
        else:
            st.info("Waiting for sensor data...")
    except:
        st.warning("Backend not reachable...")
    time.sleep(5)

