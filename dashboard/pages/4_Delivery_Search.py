import os
import pandas as pd
import requests
import streamlit as st

API_BASE_URL = os.getenv("API_BASE_URL", "http://api:8000")
st.title("Delivery Search")

delivery_id = st.text_input("Delivery ID")
if delivery_id:
    delivery_response = requests.get(f"{API_BASE_URL}/deliveries/{delivery_id}", timeout=10)
    if delivery_response.status_code == 404:
        st.warning("Delivery not found.")
    else:
        delivery_response.raise_for_status()
        st.subheader("Delivery")
        st.json(delivery_response.json())
        st.subheader("Event History")
        events = requests.get(f"{API_BASE_URL}/deliveries/{delivery_id}/events", timeout=10).json()
        st.dataframe(pd.DataFrame(events), use_container_width=True)

