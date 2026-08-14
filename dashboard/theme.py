import streamlit as st


def apply_terminal_theme():

    st.markdown(
        """
<style>

/* ============================================================
   GLOBAL
   ============================================================ */

.stApp {
    background: #050607 !important;
    color: #d7d7d7 !important;
    font-family: Consolas, "Courier New", monospace !important;
}

.block-container {
    padding-top: 1rem !important;
    max-width: 100% !important;
}


/* ============================================================
   SIDEBAR
   ============================================================ */

[data-testid="stSidebar"] {
    background: #050607 !important;
    border-right: 1px solid #292929 !important;
}

[data-testid="stSidebar"] > div:first-child {
    background: #050607 !important;
}

[data-testid="stSidebarNav"] {
    background: #050607 !important;
    padding-top: 5px !important;
}

[data-testid="stSidebarNav"] a {
    background: #050607 !important;
    border-radius: 0 !important;
    border-left: 2px solid transparent !important;

    margin: 2px 12px !important;
    padding: 9px 10px !important;

    color: #999 !important;

    font-family: Consolas, "Courier New", monospace !important;
    font-size: 13px !important;
}

[data-testid="stSidebarNav"] a:hover {
    background: #0b0c0d !important;
    color: #f0a500 !important;
    border-left: 2px solid #f0a500 !important;
}

[data-testid="stSidebarNav"] a[aria-current="page"] {
    background: #08090a !important;
    color: #f0a500 !important;
    border-left: 2px solid #f0a500 !important;
    font-weight: 800 !important;
}

[data-testid="stSidebarNav"] a[aria-current="page"] span::before {
    content: "> ";
    color: #f0a500 !important;
}

[data-testid="stSidebarNav"] svg {
    color: #555 !important;
}

[data-testid="stSidebarNav"] a[aria-current="page"] svg {
    color: #f0a500 !important;
}


/* ============================================================
   TERMINAL BRAND
   ============================================================ */

/* ============================================================
   TERMINAL TOP BAR
   ============================================================ */

.terminal-bar {
    width: 100%;
    min-height: 38px;

    display: flex;
    align-items: center;

    gap: 0;

    box-sizing: border-box;

    padding: 0 10px;
    margin-bottom: 14px;

    background: #090a0b;

    border: 1px solid #292929;
    border-left: 3px solid #f0a500;

    font-family: Consolas, "Courier New", monospace;
    font-size: 11px;

    letter-spacing: .4px;

    overflow: hidden;
}


/* Individual terminal fields */

.terminal-bar .terminal-item {
    white-space: nowrap;
    flex-shrink: 0;

    padding: 0 10px;

    border-right: 1px solid #333;
}

.terminal-bar .terminal-item:last-child {
    border-right: none;
}


/* Brand */

.terminal-bar .brand {
    color: #f0a500;
    font-weight: 800;
}


/* Status */

.terminal-bar .green {
    color: #00d084;
}

.terminal-bar .red {
    color: #ff4d4d;
}

.terminal-bar .amber {
    color: #f0a500;
}

.terminal-bar .cyan {
    color: #00c8e8;
}

.terminal-bar .muted {
    color: #666;
}


/* Small screens */

@media (max-width: 1100px) {

    .terminal-bar {
        font-size: 9px;
    }

    .terminal-bar .terminal-item {
        padding: 0 6px;
    }

}


/* Very small screens */

@media (max-width: 800px) {

    .terminal-bar {
        overflow-x: auto;
    }

    .terminal-bar::-webkit-scrollbar {
        height: 2px;
    }

}
/* ============================================================
   SIDEBAR BRANDING
   ============================================================ */

[data-testid="stSidebar"]::before {
    content: "⚡ SWIFTROUTE // OPS-03";

    display: block;

    margin: 18px 14px 12px 14px;
    padding: 10px;

    background: #08090a;

    border-top: 2px solid #f0a500;
    border-bottom: 1px solid #292929;

    color: #f0a500;

    font-family: Consolas, "Courier New", monospace;
    font-size: 12px;
    font-weight: 800;

    letter-spacing: .8px;
}


/* Hide Streamlit's default app label */

# [data-testid="stSidebarNav"] > ul > li:first-child > div:first-child {
#     display: none !important;
# }
/* ============================================================
   RESPONSIVE MAIN CONTENT
   ============================================================ */

[data-testid="stMainBlockContainer"] {
    max-width: 100% !important;
    width: 100% !important;
}


/* Prevent columns from forcing horizontal overflow */

[data-testid="stHorizontalBlock"] {
    width: 100% !important;
    max-width: 100% !important;
}


/* Mobile / narrow window */

@media (max-width: 900px) {

    .block-container {
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }

}

/* ============================================================
   PAGE TITLE
   ============================================================ */

.terminal-title {
    color: #f0a500;

    font-family: Consolas, "Courier New", monospace;

    font-size: 26px;
    font-weight: 800;

    letter-spacing: 1px;

    margin-top: 10px;
}

.terminal-subtitle {
    color: #666;

    font-family: Consolas, "Courier New", monospace;

    font-size: 10px;
    letter-spacing: 1px;

    margin-bottom: 14px;
}


/* ============================================================
   PANELS
   ============================================================ */

.panel {
    background: #08090a !important;
    border: 1px solid #292929 !important;

    margin-bottom: 10px;
}

.panel-header {
    padding: 8px 10px;

    background: #0d0e10;

    border-bottom: 1px solid #292929;

    color: #f0a500;

    font-family: Consolas, "Courier New", monospace;

    font-size: 12px;
    font-weight: 800;

    letter-spacing: .7px;
}


/* ============================================================
   KPI CARDS
   ============================================================ */

.kpi {
    background: #08090a;

    border: 1px solid #292929;
    border-top: 2px solid #444;

    padding: 12px;

    min-height: 82px;
}

.kpi-label {
    color: #666;

    font-family: Consolas, "Courier New", monospace;

    font-size: 9px;
    letter-spacing: 1px;
}

.kpi-value {
    margin-top: 7px;

    font-family: Consolas, "Courier New", monospace;

    font-size: 22px;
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


/* ============================================================
   FOOTER
   ============================================================ */

.footer {
    margin-top: 10px;
    padding: 8px 10px;

    background: #08090a;

    border: 1px solid #292929;

    color: #555;

    font-family: Consolas, "Courier New", monospace;
    font-size: 10px;
}

</style>
""",
        unsafe_allow_html=True,
    )