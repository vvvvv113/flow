import streamlit as st


def citation_card(theory: str, apa: str, plain: str) -> None:
    if st.session_state.get("mode") != "tutorial":
        return
    st.markdown(
        f"""<div class="citation-card">
  <span class="citation-tag">{theory}</span>
  <p>{plain}</p>
  <cite>{apa}</cite>
</div>""",
        unsafe_allow_html=True,
    )


def citation_from_key(key: str) -> None:
    from data.content import CONTENT
    c = CONTENT["citations"].get(key, {})
    if c:
        citation_card(c["theory"], c["apa"], c["plain"])
