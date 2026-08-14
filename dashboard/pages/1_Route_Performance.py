import os
import pandas as pd
import requests
import streamlit as st

API_BASE_URL = os.getenv("API_BASE_URL", "http://api:8000")
st.title("Route Performance")

data = requests.get(f"{API_BASE_URL}/routes?limit=200", timeout=10).json()
df = pd.DataFrame(data)
if df.empty:
    st.info("No route metrics available yet.")
else:
    st.dataframe(df.style.background_gradient(subset=["delay_rate", "average_delay_minutes"], cmap="Reds"), use_container_width=True)
    worst = df.sort_values("delay_rate", ascending=False).head(10)
    st.subheader("Worst Performing Routes")
    st.bar_chart(worst.set_index("route_id")["delay_rate"])

