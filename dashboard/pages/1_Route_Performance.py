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
    page_title="SwiftRoute // Route Performance",
    page_icon="⚡",
    layout="wide",
)

apply_terminal_theme()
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
    border-left: 3px solid #f0a500;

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

.muted {
    color: #666;
}

.title {
    color: #f0a500;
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

.kpi-green {
    border-top-color: #00d084;
}

.kpi-green .kpi-value {
    color: #00d084;
}

.kpi-red {
    border-top-color: #ff4d4d;
}

.kpi-red .kpi-value {
    color: #ff4d4d;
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
    <span class="brand">⚡ SWIFTROUTE // ROUTE TERMINAL</span>
    <span class="muted">|</span>
    <span>OPS-02</span>
    <span class="green">● API CONNECTED</span>
    <span class="muted">|</span>
    <span>ROUTE ANALYTICS</span>
    <span class="muted">|</span>
    <span>LIVE DATA</span>
</div>

<div class="title">
    ROUTE PERFORMANCE
</div>

<div class="subtitle">
    ROUTE RELIABILITY // DELAY ANALYSIS // DELIVERY PERFORMANCE
</div>
""",
    unsafe_allow_html=True,
)


# ============================================================
# LOAD DATA
# ============================================================

try:
    response = requests.get(
        f"{API_BASE_URL}/routes?limit=200",
        timeout=10,
    )
    response.raise_for_status()

    data = response.json()
    df = pd.DataFrame(data)

except Exception as exc:
    st.error("ROUTE API CONNECTION FAILED")
    st.code(str(exc))
    st.stop()


# ============================================================
# EMPTY STATE
# ============================================================

if df.empty:

    st.markdown(
        """
<div class="panel">
    <div class="panel-header">
        01 // ROUTE TELEMETRY
    </div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.warning("NO ROUTE METRICS AVAILABLE YET.")
    st.stop()


# ============================================================
# DATA PREPARATION
# ============================================================

df = df.copy()

for col in ["delay_rate", "average_delay_minutes"]:
    if col in df.columns:
        df[col] = pd.to_numeric(
            df[col],
            errors="coerce",
        ).fillna(0)


# ============================================================
# KPI CALCULATIONS
# ============================================================

total_routes = len(df)

avg_delay = (
    df["average_delay_minutes"].mean()
    if "average_delay_minutes" in df.columns
    else 0
)

avg_delay_rate = (
    df["delay_rate"].mean()
    if "delay_rate" in df.columns
    else 0
)

worst_route = (
    df.loc[df["delay_rate"].idxmax(), "route_id"]
    if "route_id" in df.columns and "delay_rate" in df.columns
    else "--"
)


# ============================================================
# KPI STRIP
# ============================================================

kpis = [
    ("TOTAL ROUTES", f"{total_routes:,}", "cyan"),
    ("AVG DELAY", f"{avg_delay:.2f} min", "amber"),
    ("AVG DELAY RATE", f"{avg_delay_rate:.2f}%", "red"),
    ("WORST ROUTE", str(worst_route), "red"),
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
# ROUTE TABLE
# ============================================================

st.markdown(
    """
<div class="panel">
    <div class="panel-header">
        02 // ROUTE PERFORMANCE MATRIX
    </div>
</div>
""",
    unsafe_allow_html=True,
)


# Don't use background_gradient here.
# It requires matplotlib.

display_df = df.copy()

if "delay_rate" in display_df.columns:
    display_df["delay_rate"] = display_df["delay_rate"].round(2)

if "average_delay_minutes" in display_df.columns:
    display_df["average_delay_minutes"] = (
        display_df["average_delay_minutes"]
        .round(2)
    )

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True,
)


# ============================================================
# WORST ROUTES
# ============================================================

st.markdown(
    """
<div class="panel">
    <div class="panel-header">
        03 // WORST PERFORMING ROUTES
    </div>
</div>
""",
    unsafe_allow_html=True,
)


worst = (
    df.sort_values(
        "delay_rate",
        ascending=False,
    )
    .head(10)
)


fig = go.Figure()

fig.add_trace(
    go.Bar(
        x=worst["delay_rate"],
        y=worst["route_id"],
        orientation="h",
        marker_color="#ff4d4d",
        text=worst["delay_rate"].round(1),
        texttemplate="%{text}%",
        textposition="outside",
        hovertemplate=(
            "<b>%{y}</b>"
            "<br>Delay Rate: %{x:.2f}%"
            "<extra></extra>"
        ),
    )
)

fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="#08090a",
    plot_bgcolor="#08090a",

    font=dict(
        family="Consolas, monospace",
        color="#888",
        size=10,
    ),

    margin=dict(
        l=20,
        r=50,
        t=15,
        b=35,
    ),

    xaxis=dict(
        title="DELAY RATE %",
        gridcolor="#202020",
        ticksuffix="%",
    ),

    yaxis=dict(
        title="",
        autorange="reversed",
    ),

    showlegend=False,

    height=400,
)

st.plotly_chart(
    fig,
    use_container_width=True,
    config={
        "displayModeBar": False,
    },
)


# ============================================================
# ROUTE RANKING
# ============================================================

st.markdown(
    """
<div class="panel">
    <div class="panel-header">
        04 // ROUTE RISK SIGNAL
    </div>
</div>
""",
    unsafe_allow_html=True,
)


risk_cols = st.columns(3)

top_delay = worst.iloc[0]["delay_rate"]

risk_cols[0].markdown(
    f"""
<div class="kpi kpi-red">
    <div class="kpi-label">HIGHEST DELAY RATE</div>
    <div class="kpi-value">{top_delay:.2f}%</div>
</div>
""",
    unsafe_allow_html=True,
)

risk_cols[1].markdown(
    f"""
<div class="kpi kpi-amber">
    <div class="kpi-label">ROUTE UNDER WATCH</div>
    <div class="kpi-value">{worst.iloc[0]["route_id"]}</div>
</div>
""",
    unsafe_allow_html=True,
)

risk_cols[2].markdown(
    f"""
<div class="kpi kpi-cyan">
    <div class="kpi-label">ROUTES ANALYZED</div>
    <div class="kpi-value">{len(df)}</div>
</div>
""",
    unsafe_allow_html=True,
)


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
<div class="footer">
    <span>ROUTE ENGINE: <b style="color:#00d084;">ONLINE</b></span>
    &nbsp;&nbsp;
    <span>ANALYTICS: <b style="color:#00d084;">READY</b></span>
    &nbsp;&nbsp;
    <span>MODE: <b style="color:#f0a500;">DEMO</b></span>
    &nbsp;&nbsp;
    <span>SWIFTROUTE // OPS-02</span>
</div>
""",
    unsafe_allow_html=True,
)