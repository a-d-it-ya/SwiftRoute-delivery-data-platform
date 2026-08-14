import os
import requests
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from theme import apply_terminal_theme


# ============================================================
# CONFIG
# ============================================================

API_BASE_URL = os.getenv("API_BASE_URL", "http://api:8000")

st.set_page_config(
    page_title="SwiftRoute // Operations Terminal",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)


apply_terminal_theme()
# ============================================================
# TERMINAL CSS
# ============================================================

st.markdown(
    """
    <style>

    /* ---------- GLOBAL ---------- */

    .stApp {
        background:
            radial-gradient(circle at 80% 0%, rgba(255, 170, 0, 0.035), transparent 30%),
            #050607;
        color: #d7d7d7;
        font-family:
            "SFMono-Regular",
            Consolas,
            "Liberation Mono",
            Menlo,
            monospace;
    }

    [data-testid="stHeader"] {
        background: #050607;
    }

    [data-testid="stToolbar"] {
        visibility: hidden;
    }

    .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
        max-width: 100%;
    }

    /* ---------- SIDEBAR ---------- */

    [data-testid="stSidebar"] {
        background: #08090a;
        border-right: 1px solid #242424;
    }

    [data-testid="stSidebar"] * {
        font-family:
            "SFMono-Regular",
            Consolas,
            monospace;
    }

    [data-testid="stSidebarNav"] {
        padding-top: 1rem;
    }

    /* ---------- TOP TERMINAL BAR ---------- */

    .terminal-bar {
        display: flex;
        align-items: center;
        gap: 14px;
        height: 38px;
        padding: 0 12px;
        margin-bottom: 8px;
        background: #090a0b;
        border: 1px solid #292929;
        border-left: 3px solid #f0a500;
        font-size: 12px;
        white-space: nowrap;
        overflow: hidden;
    }

    .terminal-brand {
        color: #f0a500;
        font-weight: 800;
        letter-spacing: 1px;
    }

    .terminal-green {
        color: #00d084;
    }

    .terminal-red {
        color: #ff4d4d;
    }

    .terminal-muted {
        color: #777;
    }

    /* ---------- TITLE ---------- */

    .system-title {
        font-size: 26px;
        font-weight: 800;
        color: #f0a500;
        letter-spacing: 1px;
        margin: 12px 0 2px 0;
    }

    .system-subtitle {
        color: #707070;
        font-size: 11px;
        letter-spacing: 1px;
        margin-bottom: 12px;
    }

    /* ---------- PANELS ---------- */

    .panel {
        background: #08090a;
        border: 1px solid #292929;
        margin-bottom: 10px;
        min-height: 100%;
    }

    .panel-header {
        background: #0d0e10;
        border-bottom: 1px solid #292929;
        padding: 7px 10px;
        color: #f0a500;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 0.7px;
    }

    .panel-body {
        padding: 10px;
    }

    /* ---------- KPI ---------- */

    .kpi {
        background: #08090a;
        border: 1px solid #292929;
        border-top: 2px solid #444;
        padding: 10px 12px;
        min-height: 84px;
    }

    .kpi-label {
        color: #777;
        font-size: 10px;
        letter-spacing: 1px;
        margin-bottom: 6px;
    }

    .kpi-value {
        color: #e6e6e6;
        font-size: 25px;
        font-weight: 800;
        line-height: 1;
    }

    .kpi-green {
        border-top-color: #00b86b;
    }

    .kpi-green .kpi-value {
        color: #00d084;
    }

    .kpi-red {
        border-top-color: #d83a3a;
    }

    .kpi-red .kpi-value {
        color: #ff5555;
    }

    .kpi-amber {
        border-top-color: #f0a500;
    }

    .kpi-amber .kpi-value {
        color: #f0a500;
    }

    .kpi-cyan {
        border-top-color: #00a8c6;
    }

    .kpi-cyan .kpi-value {
        color: #00c8e8;
    }

    /* ---------- STATUS ---------- */

    .status-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 6px;
    }

    .status-item {
        border: 1px solid #242424;
        background: #0b0c0d;
        padding: 9px;
    }

    .status-label {
        color: #666;
        font-size: 9px;
        letter-spacing: 1px;
    }

    .status-value {
        margin-top: 4px;
        font-size: 13px;
        font-weight: 700;
    }

    .online {
        color: #00d084;
    }

    .warning {
        color: #f0a500;
    }

    .offline {
        color: #ff5555;
    }

    /* ---------- FOOTER ---------- */

    .system-footer {
        margin-top: 5px;
        padding: 7px 10px;
        background: #08090a;
        border: 1px solid #292929;
        color: #555;
        font-size: 10px;
        letter-spacing: 0.5px;
    }

    .system-footer span {
        margin-right: 24px;
    }

    /* ---------- STREAMLIT CHART CLEANUP ---------- */

    [data-testid="stVerticalBlockBorderWrapper"] {
        background: transparent;
    }

    div[data-testid="stMetric"] {
        display: none;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# API
# ============================================================

def api_get(path: str):
    response = requests.get(
        f"{API_BASE_URL}{path}",
        timeout=10,
    )
    response.raise_for_status()
    return response.json()


@st.cache_data(ttl=30)
def load_overview():
    return api_get("/metrics/overview")


@st.cache_data(ttl=60)
def load_daily():
    return pd.DataFrame(
        api_get("/metrics/daily?limit=60")
    )


# ============================================================
# LOAD DATA
# ============================================================

try:
    overview = load_overview()
    daily = load_daily()

    api_status = True

except Exception as exc:
    overview = {}
    daily = pd.DataFrame()
    api_status = False
    api_error = str(exc)


# ============================================================
# TOP TERMINAL BAR
# ============================================================

st.markdown(
    """
    <div class="terminal-bar">
        <span class="terminal-item brand">⚡ SWIFTROUTE // TERMINAL</span>
        <span class="terminal-item">OPS-01</span>
        <span class="terminal-item green">● API CONNECTED</span>
        <span class="terminal-item amber">MODE: OPERATIONS</span>
        <span class="terminal-item cyan">DATA: LIVE</span>
    </div>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# TITLE
# ============================================================

st.markdown(
    """
    <div class="system-title">
        SWIFTROUTE LOGISTICS OPERATIONS
    </div>

    <div class="system-subtitle">
        REAL-TIME DELIVERY INTELLIGENCE // ROUTE TELEMETRY // OPERATIONAL ANALYTICS
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# KPI STRIP
# ============================================================

active = overview.get("active_deliveries", 0)
completed = overview.get("completed_deliveries", 0)
delayed = overview.get("delayed_deliveries", 0)
on_time = overview.get("on_time_percentage", 0)
avg_delivery = overview.get("average_delivery_minutes", 0)
avg_delay = overview.get("average_delay_minutes", 0)


def fmt(value, suffix=""):
    if value is None:
        return "--"

    if isinstance(value, float):
        return f"{value:,.2f}{suffix}"

    return f"{value:,}{suffix}"


kpis = [
    ("ACTIVE DELIVERIES", fmt(active), "cyan"),
    ("COMPLETED", fmt(completed), "green"),
    ("DELAYED", fmt(delayed), "red"),
    ("ON-TIME", fmt(on_time, "%"), "amber"),
    ("AVG DELIVERY", fmt(avg_delivery, " min"), "cyan"),
    ("AVG DELAY", fmt(avg_delay, " min"), "red"),
]

cols = st.columns(6, gap="small")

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
# EMPTY DATA
# ============================================================

if not api_status:

    st.error(
        "API CONNECTION FAILED. "
        "Check that the FastAPI container is running."
    )

    st.code(api_error)

    st.stop()


if daily.empty:

    st.warning(
        "NO ANALYTICS DATA AVAILABLE. "
        "Run historical generation and dbt build."
    )

    st.stop()


# ============================================================
# PREP DATA
# ============================================================

daily["metric_date"] = pd.to_datetime(
    daily["metric_date"]
)

daily = daily.sort_values("metric_date")


# ============================================================
# PLOTLY THEME
# ============================================================

def terminal_chart():
    fig = go.Figure()

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#08090a",
        plot_bgcolor="#08090a",
        font=dict(
            family="Consolas, monospace",
            color="#777777",
            size=10,
        ),
        margin=dict(
            l=35,
            r=15,
            t=15,
            b=30,
        ),
        hovermode="x unified",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.01,
            xanchor="left",
            x=0,
            font=dict(size=9),
        ),
        xaxis=dict(
            showgrid=False,
            linecolor="#292929",
            tickfont=dict(size=9),
        ),
        yaxis=dict(
            gridcolor="#202020",
            zeroline=False,
            linecolor="#292929",
            tickfont=dict(size=9),
        ),
    )

    return fig


# ============================================================
# DELIVERY FLOW + ON-TIME
# ============================================================

left, right = st.columns([1.55, 1], gap="small")


with left:

    st.markdown(
        """
        <div class="panel">
            <div class="panel-header">
                02 // DELIVERY FLOW · DAILY VOLUME
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    fig = terminal_chart()

    fig.add_trace(
        go.Scatter(
            x=daily["metric_date"],
            y=daily["total_deliveries"],
            name="TOTAL",
            mode="lines",
            line=dict(
                color="#f0a500",
                width=2,
            ),
        )
    )

    fig.add_trace(
        go.Scatter(
            x=daily["metric_date"],
            y=daily["completed_deliveries"],
            name="COMPLETED",
            mode="lines",
            line=dict(
                color="#00d084",
                width=1.5,
            ),
        )
    )

    fig.add_trace(
        go.Scatter(
            x=daily["metric_date"],
            y=daily["delayed_deliveries"],
            name="DELAYED",
            mode="lines",
            line=dict(
                color="#ff4d4d",
                width=1.5,
            ),
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": False,
        },
    )


with right:

    st.markdown(
        """
        <div class="panel">
            <div class="panel-header">
                03 // ON-TIME PERFORMANCE
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    fig = terminal_chart()

    fig.add_trace(
        go.Scatter(
            x=daily["metric_date"],
            y=daily["on_time_percentage"],
            name="ON-TIME %",
            mode="lines",
            fill="tozeroy",
            line=dict(
                color="#00c8e8",
                width=2,
            ),
            fillcolor="rgba(0,200,232,0.06)",
        )
    )

    fig.update_yaxes(
        ticksuffix="%",
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": False,
        },
    )


# ============================================================
# DELAY + CANCELLATIONS
# ============================================================

left, right = st.columns([1, 1], gap="small")


with left:

    st.markdown(
        """
        <div class="panel">
            <div class="panel-header">
                04 // DELAY TELEMETRY
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    fig = terminal_chart()

    fig.add_trace(
        go.Bar(
            x=daily["metric_date"],
            y=daily["average_delay_minutes"],
            name="AVG DELAY",
            marker_color="#ff4d4d",
        )
    )

    fig.update_yaxes(
        ticksuffix=" min",
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": False,
        },
    )


with right:

    st.markdown(
        """
        <div class="panel">
            <div class="panel-header">
                05 // CANCELLATION SIGNAL
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    fig = terminal_chart()

    fig.add_trace(
        go.Bar(
            x=daily["metric_date"],
            y=daily["cancelled_deliveries"],
            name="CANCELLED",
            marker_color="#f0a500",
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": False,
        },
    )


# ============================================================
# OPERATIONAL STATUS
# ============================================================

st.html("""
<div class="panel">
    <div class="panel-header">06 // SYSTEM STATUS</div>

    <div class="panel-body">
        <div class="status-grid">

            <div class="status-item">
                <div class="status-label">API</div>
                <div class="status-value online">● CONNECTED</div>
            </div>

            <div class="status-item">
                <div class="status-label">ANALYTICS</div>
                <div class="status-value online">● AVAILABLE</div>
            </div>

            <div class="status-item">
                <div class="status-label">DATA PIPELINE</div>
                <div class="status-value online">● OPERATIONAL</div>
            </div>

            <div class="status-item">
                <div class="status-label">MONITORING</div>
                <div class="status-value warning">● DEMO MODE</div>
            </div>

        </div>
    </div>
</div>
""")

# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="system-footer">
        <span>SYSTEM: <b style="color:#00d084;">ONLINE</b></span>
        <span>API: <b style="color:#00d084;">CONNECTED</b></span>
        <span>ANALYTICS: <b style="color:#00d084;">READY</b></span>
        <span>MODE: <b style="color:#f0a500;">DEMO</b></span>
        <span>SWIFTROUTE v1.0</span>
    </div>
    """,
    unsafe_allow_html=True,
)