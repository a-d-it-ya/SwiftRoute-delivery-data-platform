import os
import requests
import pandas as pd
import streamlit as st
from theme import apply_terminal_theme


# ============================================================
# CONFIG
# ============================================================

API_BASE_URL = os.getenv("API_BASE_URL", "http://api:8000")

st.set_page_config(
    page_title="SwiftRoute // Delivery Search",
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
    border-left: 3px solid #00c8e8;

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
    color: #00c8e8;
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
    font-size: 20px;
    font-weight: 800;
    word-break: break-word;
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

.search-box {
    background: #08090a;
    border: 1px solid #292929;
    padding: 14px;
    margin-bottom: 12px;
}

.timeline-item {
    border-left: 2px solid #00c8e8;
    padding: 8px 12px;
    margin-left: 8px;
    margin-bottom: 8px;
    background: #090a0b;
}

.timeline-title {
    color: #00c8e8;
    font-size: 11px;
    font-weight: 800;
}

.timeline-text {
    color: #888;
    font-size: 10px;
    margin-top: 3px;
}

.not-found {
    border: 1px solid #ff4d4d;
    border-left: 3px solid #ff4d4d;
    background: #100809;
    padding: 14px;
    color: #ff4d4d;
    font-size: 11px;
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
    <span class="brand">⚡ SWIFTROUTE // DELIVERY TERMINAL</span>
    <span class="muted">|</span>
    <span>OPS-05</span>
    <span class="cyan">● SEARCH ENGINE</span>
    <span class="muted">|</span>
    <span>DELIVERY TRACE</span>
</div>

<div class="title">
    DELIVERY SEARCH
</div>

<div class="subtitle">
    DELIVERY LOOKUP // EVENT HISTORY // OPERATIONAL TRACE
</div>
""",
    unsafe_allow_html=True,
)


# ============================================================
# SEARCH
# ============================================================

st.markdown(
    """
<div class="panel">
    <div class="panel-header">
        01 // DELIVERY LOOKUP
    </div>
</div>
""",
    unsafe_allow_html=True,
)

delivery_id = st.text_input(
    "DELIVERY ID",
    placeholder="Enter delivery ID...",
    label_visibility="visible",
)


# ============================================================
# EMPTY SEARCH
# ============================================================

if not delivery_id:

    st.markdown(
        """
<div class="search-box">
    <span style="color:#666;">
        WAITING FOR DELIVERY IDENTIFIER...
    </span>
    <br>
    <span style="color:#333;">
        Enter a Delivery ID above to begin trace.
    </span>
</div>
""",
        unsafe_allow_html=True,
    )


# ============================================================
# SEARCH DELIVERY
# ============================================================

else:

    delivery_id = delivery_id.strip()

    try:

        delivery_response = requests.get(
            f"{API_BASE_URL}/deliveries/{delivery_id}",
            timeout=10,
        )

    except Exception as exc:

        st.error("DELIVERY API CONNECTION FAILED")
        st.code(str(exc))
        st.stop()


    # ========================================================
    # NOT FOUND
    # ========================================================

    if delivery_response.status_code == 404:

        st.markdown(
            f"""
<div class="not-found">
    ⚠ DELIVERY NOT FOUND
    <br><br>
    IDENTIFIER: {delivery_id}
</div>
""",
            unsafe_allow_html=True,
        )

        st.stop()


    # ========================================================
    # OTHER API ERROR
    # ========================================================

    delivery_response.raise_for_status()

    delivery = delivery_response.json()


    # ========================================================
    # DELIVERY DETAILS
    # ========================================================

    st.markdown(
        """
<div class="panel">
    <div class="panel-header">
        02 // DELIVERY STATUS
    </div>
</div>
""",
        unsafe_allow_html=True,
    )


    # Try common field names without assuming every API response
    # has every field.

    route_id = delivery.get("route_id", "--")
    driver_name = delivery.get("driver_name", "--")
    status = delivery.get("status", "--")
    customer_id = delivery.get("customer_id", "--")


    # Status colour

    status_upper = str(status).upper()

    if "DELAY" in status_upper:
        status_class = "red"
    elif status_upper in ["COMPLETED", "DELIVERED", "ON_TIME"]:
        status_class = "green"
    else:
        status_class = "amber"


    cols = st.columns(4, gap="small")


    cols[0].markdown(
        f"""
<div class="kpi kpi-cyan">
    <div class="kpi-label">DELIVERY ID</div>
    <div class="kpi-value">{delivery_id}</div>
</div>
""",
        unsafe_allow_html=True,
    )


    cols[1].markdown(
        f"""
<div class="kpi kpi-{status_class}">
    <div class="kpi-label">STATUS</div>
    <div class="kpi-value">{status}</div>
</div>
""",
        unsafe_allow_html=True,
    )


    cols[2].markdown(
        f"""
<div class="kpi kpi-amber">
    <div class="kpi-label">ROUTE</div>
    <div class="kpi-value">{route_id}</div>
</div>
""",
        unsafe_allow_html=True,
    )


    cols[3].markdown(
        f"""
<div class="kpi kpi-cyan">
    <div class="kpi-label">DRIVER</div>
    <div class="kpi-value">{driver_name}</div>
</div>
""",
        unsafe_allow_html=True,
    )


    st.write("")


    # ========================================================
    # ADDITIONAL DELIVERY INFORMATION
    # ========================================================

    st.markdown(
        """
<div class="panel">
    <div class="panel-header">
        03 // DELIVERY METADATA
    </div>
</div>
""",
        unsafe_allow_html=True,
    )


    metadata = pd.DataFrame(
        [
            {
                "FIELD": key,
                "VALUE": value,
            }
            for key, value in delivery.items()
        ]
    )


    st.dataframe(
        metadata,
        use_container_width=True,
        hide_index=True,
    )


    # ========================================================
    # EVENT HISTORY
    # ========================================================

    st.markdown(
        """
<div class="panel">
    <div class="panel-header">
        04 // EVENT HISTORY
    </div>
</div>
""",
        unsafe_allow_html=True,
    )


    try:

        events_response = requests.get(
            f"{API_BASE_URL}/deliveries/{delivery_id}/events",
            timeout=10,
        )

        events_response.raise_for_status()

        events = events_response.json()

    except Exception as exc:

        st.error("EVENT HISTORY UNAVAILABLE")
        st.code(str(exc))
        events = []


    events_df = pd.DataFrame(events)


    if events_df.empty:

        st.info("NO EVENT HISTORY AVAILABLE.")


    else:

        # ----------------------------------------------------
        # Visual timeline
        # ----------------------------------------------------

        for _, event in events_df.iterrows():

            values = [
                str(value)
                for value in event.tolist()
                if pd.notna(value)
            ]

            if not values:
                continue

            event_title = values[0]
            event_text = " | ".join(values[1:])

            st.markdown(
                f"""
<div class="timeline-item">
    <div class="timeline-title">
        ● {event_title}
    </div>
    <div class="timeline-text">
        {event_text}
    </div>
</div>
""",
                unsafe_allow_html=True,
            )


        # ----------------------------------------------------
        # Raw event table
        # ----------------------------------------------------

        st.markdown(
            """
<div class="panel">
    <div class="panel-header">
        05 // RAW EVENT STREAM
    </div>
</div>
""",
            unsafe_allow_html=True,
        )

        st.dataframe(
            events_df,
            use_container_width=True,
            hide_index=True,
        )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
<div class="footer"><span>SEARCH ENGINE: <b style="color:#00d084;">ONLINE</b></span>&nbsp;&nbsp;<span>EVENT TRACE: <b style="color:#00d084;">READY</b></span>&nbsp;&nbsp;<span>MODE: <b style="color:#f0a500;">OPS</b></span>&nbsp;&nbsp;<span>SWIFTROUTE // OPS-05</span></div>
""",
    unsafe_allow_html=True,
)   