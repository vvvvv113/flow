import streamlit as st


def render_sticky_note(text: str) -> None:
    st.markdown(
        f'<div class="sticky-note">{text}</div>',
        unsafe_allow_html=True,
    )
