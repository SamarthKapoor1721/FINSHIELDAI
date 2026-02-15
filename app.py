import streamlit as st

# Import modules
from modules import (
    fraud_basic,
    market_analysis,
    aml_checker,
    upi_growth,
    upi_fraud_ml,
    aeps_dashboard,
    cybersecurity_risk,
    bnpl_risk,
)


st.set_page_config(
    page_title="FinTech Intelligence Suite",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)


# Dark monotheme styling: enforce a consistent, high-contrast dark UI
st.markdown(
    """
    <style>
    :root {
        --bg: #0b1220;      /* page background */
        --panel: #0f1726;   /* panel / card */
        --muted: #94a3b8;   /* secondary text */
        --text: #e6eef8;    /* primary text */
        --accent: #2563eb;  /* accent / buttons */
    }

    /* Base page and text */
    html, body, [class*="css"] { background-color: var(--bg) !important; color: var(--text) !important; font-size:16px; }

    /* Hide Streamlit default chrome */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }

    /* App container */
    .stApp { background-color: var(--bg) !important; color: var(--text) !important; }

    /* Module cards: slightly lighter than background with subtle border/shadow */
    .module-box {
        padding: 14px;
        border-radius: 10px;
        background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
        color: var(--text);
        box-shadow: 0 10px 30px rgba(2,6,23,0.6);
        border: 1px solid rgba(255,255,255,0.03);
        margin-bottom: 12px;
    }

    /* Force readable heading and paragraph colors */
    h1, h2, h3, h4, h5, h6, p, span, div { color: var(--text) !important; }

    /* Sidebar: keep distinct but in the same dark palette */
    [data-testid="stSidebar"] { background-color: #071226 !important; color: var(--text) !important; }
    [data-testid="stSidebar"] h2, [data-testid="stSidebar"] .css-1d391kg { color: var(--text) !important; }

    /* Buttons and inputs: accent color for clarity */
    button, .stButton>button { background-color: var(--accent) !important; color: white !important; border: none !important; }

    /* Ensure tables and charts have readable background */
    .stDataFrame, .stTable { color: var(--text) !important; }

    </style>
    """,
    unsafe_allow_html=True,
)


st.title("🏦 FinTech Intelligence & Risk Analytics Platform")


MODULES = {
    "Home": {
        "module": None,
        "emoji": "🏠",
        "description": "Overview and quick links to each analysis module.",
    },
    "Transaction Fraud Flagging": {
        "module": fraud_basic,
        "emoji": "🕵️",
        "description": "Quick transaction-level fraud flags and rules-based scoring.",
    },
    "Market Price Analysis": {
        "module": market_analysis,
        "emoji": "📈",
        "description": "Historical and live market price charts and indicators.",
    },
    "AML Compliance Checker": {
        "module": aml_checker,
        "emoji": "🔍",
        "description": "Sanctions screening, PEP checks, and AML rule validations.",
    },
    "UPI Growth Forecast": {
        "module": upi_growth,
        "emoji": "📊",
        "description": "Forecasts and trend analysis for UPI usage growth.",
    },
    "UPI Fraud ML": {
        "module": upi_fraud_ml,
        "emoji": "🤖",
        "description": "Machine learning models to score probable UPI fraud.",
    },
    "AEPS Rural Dashboard": {
        "module": aeps_dashboard,
        "emoji": "🌾",
        "description": "Rural AEPS activity visualizations and hotspots.",
    },
    "Cybersecurity Risk Scoring": {
        "module": cybersecurity_risk,
        "emoji": "🛡️",
        "description": "Assess network and application security posture and risk.",
    },
    "BNPL Default Risk": {
        "module": bnpl_risk,
        "emoji": "💳",
        "description": "Credit default risk scoring for BNPL portfolios.",
    },
}


with st.sidebar:
    st.header("Navigation")
    selection = st.radio(
        "Choose module",
        list(MODULES.keys()),
        index=1,
        key="selection",
    )

    st.markdown("---")
    st.caption("FinTech Intelligence Suite — quick access to analytics and risk modules.")

    with st.expander("Module descriptions", expanded=False):
        for name, meta in MODULES.items():
            st.markdown(f"**{meta['emoji']} {name}** — {meta['description']}")

    st.markdown("---")
    st.markdown("Built with Streamlit — your data, visualized and scored.")


def render_kpis():
    c1, c2, c3 = st.columns([1, 2, 1])
    c1.metric("Modules", len(MODULES) - 1)
    c2.metric("Active", selection)
    c3.metric("Version", "0.1.0")


def render_home():
    st.subheader("Overview")
    st.markdown(
        "This dashboard brings together multiple FinTech analytics modules into one place. "
        "Select a module from the left to open its interactive page."
    )

    render_kpis()

    st.markdown("---")
    st.markdown("### Quick links")
    cols = st.columns(3)
    idx = 0
    for name, meta in MODULES.items():
        if name == "Home":
            continue
        with cols[idx % 3]:
            st.markdown(f"<div class='module-box'><h4>{meta['emoji']} {name}</h4><p>{meta['description']}</p></div>", unsafe_allow_html=True)
            # navigation button that sets the selected module in session state via callback
            def _go(n=name):
                st.session_state["selection"] = n

            st.button("Open", key=f"open_{name}", on_click=_go)
        idx += 1


def run_selected_module(name: str):
    meta = MODULES.get(name)
    if not meta:
        st.error("Unknown module selected")
        return

    mod = meta.get("module")
    st.header(f"{meta['emoji']} {name}")
    st.write(meta.get("description"))

    # Provide a little container for the module's UI so exceptions don't break the whole app
    with st.container():
        if mod is None:
            render_home()
            return

        try:
            # call the module's run() function if present
            if hasattr(mod, "run"):
                mod.run()
            else:
                st.warning("This module does not implement a run() function yet.")
        except Exception as e:
            st.error("The module raised an error while running. See details below.")
            st.exception(e)


# Router
if selection == "Home":
    render_home()
else:
    run_selected_module(selection)

st.markdown("---")
st.caption("Need customization or a new module? Open an issue or reach out to the repo maintainer.")

