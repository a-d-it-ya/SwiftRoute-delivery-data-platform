import os
import requests
import pandas as pd
import streamlit as st

API_BASE_URL = os.getenv("API_BASE_URL", "http://api:8000")

st.set_page_config(page_title="SwiftRoute Operations", page_icon="SR", layout="wide")
st.title("SwiftRoute Logistics Operations")


def api_get(path: str):
    response = requests.get(f"{API_BASE_URL}{path}", timeout=10)
    response.raise_for_status()
    return response.json()


@st.cache_data(ttl=30)
def load_overview():
    return api_get("/metrics/overview")


@st.cache_data(ttl=60)
def load_daily():
    return pd.DataFrame(api_get("/metrics/daily?limit=60"))


overview = load_overview()
cols = st.columns(6)
cols[0].metric("Active Deliveries", overview.get("active_deliveries", 0))
cols[1].metric("Completed", overview.get("completed_deliveries", 0))
cols[2].metric("Delayed", overview.get("delayed_deliveries", 0))
cols[3].metric("On-Time %", overview.get("on_time_percentage"))
cols[4].metric("Avg Delivery Min", overview.get("average_delivery_minutes"))
cols[5].metric("Avg Delay Min", overview.get("average_delay_minutes"))

daily = load_daily()
if daily.empty:
    st.info("No analytics data yet. Run historical generation and dbt build.")
else:
    daily["metric_date"] = pd.to_datetime(daily["metric_date"])
    daily = daily.sort_values("metric_date")
    c1, c2 = st.columns(2)
    c1.subheader("Deliveries by Day")
    c1.line_chart(daily.set_index("metric_date")[["total_deliveries", "completed_deliveries", "delayed_deliveries"]])
    c2.subheader("On-Time Percentage")
    c2.line_chart(daily.set_index("metric_date")["on_time_percentage"])
    c3, c4 = st.columns(2)
    c3.subheader("Average Delay")
    c3.bar_chart(daily.set_index("metric_date")["average_delay_minutes"])
    c4.subheader("Cancellation Trend")
    c4.bar_chart(daily.set_index("metric_date")["cancelled_deliveries"])

