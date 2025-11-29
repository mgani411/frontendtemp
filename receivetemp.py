import streamlit as st
import requests
import time

st.title("ESP32 Temperature Monitor")

API_URL = "http://172.20.10.2:5000/get_temperature"

# Create placeholders for live update
id_placeholder = st.empty()
temp_placeholder = st.empty()

while True:
    try:
        response = requests.get(API_URL)
        if response.status_code == 200:
            data = response.json()
            id_placeholder.metric(label="ID", value=data.get('id', 'N/A'))
            temp_placeholder.metric(label="Temperature (°C)", value=data.get('temperature', 'N/A'))
        else:
            id_placeholder.text("Failed to fetch data")
            temp_placeholder.text("")
    except Exception as e:
        id_placeholder.text("Error fetching data")
        temp_placeholder.text(str(e))

    time.sleep(5)  # refresh every 5 seconds