import os
import pandas as pd
import requests
import streamlit as st
from streamlit_autorefresh import st_autorefresh

API_BASE_URL = os.getenv("API_BASE_URL", "http://api:8000")
st.title("Live Monitoring")
st_autorefresh(interval=15000, key="live-refresh")

active = requests.get(f"{API_BASE_URL}/deliveries?limit=100&status=LIKELY_DELAYED", timeout=10).json()
alerts = requests.get(f"{API_BASE_URL}/alerts", timeout=10).json()

c1, c2 = st.columns(2)
c1.subheader("Likely Delayed Deliveries")
c1.dataframe(pd.DataFrame(active), use_container_width=True)
c2.subheader("Recent Delay Alerts")
c2.dataframe(pd.DataFrame(alerts), use_container_width=True)

