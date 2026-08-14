import os
import requests
import pandas as pd
import streamlit as st
from streamlit_autorefresh import st_autorefresh
from theme import apply_terminal_theme



# ============================================================
# CONFIG
# ============================================================

API_BASE_URL = os.getenv("API_BASE_URL", "http://api:8000")

st.set_page_config(
    page_title="SwiftRoute // Live Monitoring",
    page_icon="⚡",
    layout="wide",
)
apply_terminal_theme()


# ============================================================
# AUTO REFRESH
# ============================================================

st_autorefresh(
    interval=15000,
    key="live-refresh",
)


# ============================================================
# TERMINAL UI
# ============================================================

st.markdown(
    """
<style>

.stApp {
    background: #050607;
    color: #d7d7d7;
    font-family: Consolas, "Courier New", monospace;
}

.block-container {
    padding-top: 1rem;
    max-width: 100%;
}

.terminal-bar {
    height: 38px;
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 0 12px;
    margin-bottom: 12px;

    background: #090a0b;
    border: 1px solid #292929;
    border-left: 3px solid #ff4d4d;

    font-size: 12px;
    letter-spacing: .5px;
}

.brand {
    color: #f0a500;
    font-weight: 800;
}

.green {
    color: #00d084;
}

.red {
    color: #ff4d4d;
}

.amber {
    color: #f0a500;
}

.cyan {
    color: #00c8e8;
}

.muted {
    color: #666;
}

.title {
    color: #ff4d4d;
    font-size: 26px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-top: 10px;
}

.subtitle {
    color: #666;
    font-size: 10px;
    letter-spacing: 1px;
    margin-bottom: 14px;
}

.panel {
    background: #08090a;
    border: 1px solid #292929;
    margin-bottom: 10px;
}

.panel-header {
    padding: 8px 10px;
    background: #0d0e10;
    border-bottom: 1px solid #292929;

    color: #f0a500;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: .7px;
}

.kpi {
    background: #08090a;
    border: 1px solid #292929;
    border-top: 2px solid #444;

    padding: 12px;
    min-height: 82px;
}

.kpi-label {
    color: #666;
    font-size: 9px;
    letter-spacing: 1px;
}

.kpi-value {
    margin-top: 7px;
    font-size: 24px;
    font-weight: 800;
}

.kpi-red {
    border-top-color: #ff4d4d;
}

.kpi-red .kpi-value {
    color: #ff4d4d;
}

.kpi-green {
    border-top-color: #00d084;
}

.kpi-green .kpi-value {
    color: #00d084;
}

.kpi-amber {
    border-top-color: #f0a500;
}

.kpi-amber .kpi-value {
    color: #f0a500;
}

.kpi-cyan {
    border-top-color: #00c8e8;
}

.kpi-cyan .kpi-value {
    color: #00c8e8;
}

.alert-box {
    border-left: 3px solid #ff4d4d;
    background: #100809;
    padding: 10px;
    margin-bottom: 7px;
}

.alert-title {
    color: #ff4d4d;
    font-size: 11px;
    font-weight: 800;
}

.alert-text {
    color: #888;
    font-size: 10px;
    margin-top: 3px;
}

.footer {
    margin-top: 10px;
    padding: 8px 10px;

    background: #08090a;
    border: 1px solid #292929;

    color: #555;
    font-size: 10px;
}

</style>
""",
    unsafe_allow_html=True,
)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    """
<div class="terminal-bar">
    <span class="brand">⚡ SWIFTROUTE // CONTROL ROOM</span>
    <span class="muted">|</span>
    <span>OPS-04</span>
    <span class="red">● LIVE MONITORING</span>
    <span class="muted">|</span>
    <span>15 SEC REFRESH</span>
</div>

<div class="title">
    LIVE MONITORING
</div>

<div class="subtitle">
    REAL-TIME DELIVERY TELEMETRY // DELAY DETECTION // OPERATIONAL ALERTS
</div>
""",
    unsafe_allow_html=True,
)


# ============================================================
# LOAD ACTIVE DELIVERIES
# ============================================================

try:
    active_response = requests.get(
        f"{API_BASE_URL}/deliveries?limit=100&status=LIKELY_DELAYED",
        timeout=10,
    )

    active_response.raise_for_status()

    active = active_response.json()

except Exception as exc:

    st.error("DELIVERY MONITORING API FAILED")
    st.code(str(exc))
    st.stop()


# ============================================================
# LOAD ALERTS
# ============================================================

try:
    alerts_response = requests.get(
        f"{API_BASE_URL}/alerts",
        timeout=10,
    )

    alerts_response.raise_for_status()

    alerts = alerts_response.json()

except Exception as exc:

    st.error("ALERT SERVICE UNAVAILABLE")
    st.code(str(exc))
    alerts = []


active_df = pd.DataFrame(active)
alerts_df = pd.DataFrame(alerts)


# ============================================================
# KPI CALCULATIONS
# ============================================================

delayed_count = len(active_df)
alert_count = len(alerts_df)

if not alerts_df.empty:
    latest_alert = "ACTIVE"
else:
    latest_alert = "CLEAR"


# ============================================================
# LIVE STATUS
# ============================================================

kpis = [
    (
        "LIKELY DELAYED",
        f"{delayed_count:,}",
        "red",
    ),
    (
        "ACTIVE ALERTS",
        f"{alert_count:,}",
        "amber",
    ),
    (
        "MONITOR STATUS",
        latest_alert,
        "green" if latest_alert == "CLEAR" else "red",
    ),
    (
        "REFRESH RATE",
        "15 SEC",
        "cyan",
    ),
]

cols = st.columns(4, gap="small")

for col, (label, value, accent) in zip(cols, kpis):

    col.markdown(
        f"""
<div class="kpi kpi-{accent}">
    <div class="kpi-label">{label}</div>
    <div class="kpi-value">{value}</div>
</div>
""",
        unsafe_allow_html=True,
    )


st.write("")


# ============================================================
# LIVE OPERATIONS
# ============================================================

left, right = st.columns(
    [1.6, 1],
    gap="medium",
)


# ============================================================
# DELAYED DELIVERIES
# ============================================================

with left:

    st.markdown(
        """
<div class="panel">
    <div class="panel-header">
        01 // LIKELY DELAYED DELIVERIES
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    if active_df.empty:

        st.success("NO LIKELY DELAYED DELIVERIES DETECTED.")

    else:

        st.dataframe(
            active_df,
            use_container_width=True,
            hide_index=True,
        )


# ============================================================
# ALERTS
# ============================================================

with right:

    st.markdown(
        """
<div class="panel">
    <div class="panel-header">
        02 // RECENT DELAY ALERTS
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    if alerts_df.empty:

        st.success("NO ACTIVE DELAY ALERTS.")

    else:

        # Show the latest alerts first when possible.
        display_alerts = alerts_df.head(12)

        for _, alert in display_alerts.iterrows():

            values = [
                str(value)
                for value in alert.tolist()
                if pd.notna(value)
            ]

            alert_text = " | ".join(values)

            st.markdown(
                f"""
<div class="alert-box">
    <div class="alert-title">
        ⚠ DELAY ALERT
    </div>
    <div class="alert-text">
        {alert_text}
    </div>
</div>
""",
                unsafe_allow_html=True,
            )


# ============================================================
# RAW ALERT DATA
# ============================================================

if not alerts_df.empty:

    st.markdown(
        """
<div class="panel">
    <div class="panel-header">
        03 // ALERT EVENT STREAM
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.dataframe(
        alerts_df,
        use_container_width=True,
        hide_index=True,
    )


# ============================================================
# SYSTEM STATUS
# ============================================================

st.markdown(
    """
<div class="panel">
    <div class="panel-header">
        04 // MONITORING STATUS
    </div>
</div>
""",
    unsafe_allow_html=True,
)

status_cols = st.columns(4)

status_cols[0].markdown(
    """
<div class="kpi kpi-green">
    <div class="kpi-label">API</div>
    <div class="kpi-value">● ONLINE</div>
</div>
""",
    unsafe_allow_html=True,
)

status_cols[1].markdown(
    """
<div class="kpi kpi-green">
    <div class="kpi-label">DELIVERY STREAM</div>
    <div class="kpi-value">● ACTIVE</div>
</div>
""",
    unsafe_allow_html=True,
)

status_cols[2].markdown(
    """
<div class="kpi kpi-green">
    <div class="kpi-label">ALERT ENGINE</div>
    <div class="kpi-value">● ACTIVE</div>
</div>
""",
    unsafe_allow_html=True,
)

status_cols[3].markdown(
    """
<div class="kpi kpi-cyan">
    <div class="kpi-label">LAST REFRESH</div>
    <div class="kpi-value">15 SEC</div>
</div>
""",
    unsafe_allow_html=True,
)


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
<div class="footer"><span>MONITOR ENGINE: <b style="color:#00d084;">ONLINE</b></span>&nbsp;&nbsp;<span>ALERT ENGINE: <b style="color:#00d084;">ACTIVE</b></span>&nbsp;&nbsp;<span>MODE: <b style="color:#f0a500;">LIVE</b></span>&nbsp;&nbsp;<span>SWIFTROUTE // OPS-04</span></div>
""",
    unsafe_allow_html=True,
)