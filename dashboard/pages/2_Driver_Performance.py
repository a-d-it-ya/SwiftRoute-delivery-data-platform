import os
import pandas as pd
import requests
import streamlit as st

API_BASE_URL = os.getenv("API_BASE_URL", "http://api:8000")
st.title("Driver Performance")

data = requests.get(f"{API_BASE_URL}/drivers?limit=200", timeout=10).json()
df = pd.DataFrame(data)
if df.empty:
    st.info("No driver metrics available yet.")
else:
    st.dataframe(df.style.background_gradient(subset=["on_time_percentage"], cmap="Greens"), use_container_width=True)
    st.subheader("Lowest On-Time Performance")
    st.bar_chart(df.sort_values("on_time_percentage").head(15).set_index("driver_name")["on_time_percentage"])

