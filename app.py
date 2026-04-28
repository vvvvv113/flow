import streamlit as st

# Entry point — redirect to Welcome page.
# All page config, CSS, and session state are handled via init_page() in each page.
st.set_page_config(
    page_title="Flow",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.switch_page("pages/0_Welcome.py")
