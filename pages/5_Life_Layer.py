import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import init_page
init_page()
from data.content import CONTENT

st.markdown('<span class="step-label">Life Layer — ongoing</span>', unsafe_allow_html=True)
st.markdown("## The Substrate")
st.markdown(
    "Flow doesn't live only in your sessions. "
    "These are the conditions that determine whether it's achievable at all — "
    "and how quickly you can enter it when you try."
)
st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)

for section in CONTENT["life_layer_sections"]:
    st.markdown(f"### {section['heading']}")
    for title, body in section["items"]:
        st.markdown(f"**{title}** — {body}")
    st.markdown("")

st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)
if st.session_state.mode == "tutorial":
    st.markdown(
        f'<div class="closing-card-tutorial">{CONTENT["closing_statement_tutorial"]}</div>',
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        f'<div class="closing-card">{CONTENT["closing_statement"]}</div>',
        unsafe_allow_html=True,
    )
