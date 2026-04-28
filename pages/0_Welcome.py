import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import init_page
init_page()
from components.citation_card import citation_from_key

st.markdown("## Flow")

# ── Introduction ──────────────────────────────────────────────────────────────

st.markdown("We've all learned about Mihaly Csikszentmihalyi's theory of flow, including these nine characteristics:")
if st.session_state.mode == "tutorial":
    citation_from_key("csikszentmihalyi_flow")

st.markdown(
    """But even after learning the theory, I still found myself asking a very practical question:

**How do we actually _get into_ flow?**

For example, we're told that flow happens when challenge and skill are balanced. But how do you adjust a task to reach that balance? 

A lot of these descriptions feel more like _what flow feels like_ after you're already in it, rather than a step-by-step method to _get_ there."""
)


st.markdown(
    """So based on Csikszentmihalyi's theory, along with insights from psychology and neuroscience research 
on attention and focus, I've put together a flow tutorial.

It's structured into **three concrete layers**, and each step is very specific and actionable.

In the next 10 minutes, you'll build a personal system — a specific ritual, a calibrated task, and a 
feedback loop — designed around how your brain actually enters deep focus.

This system doesn't rely on motivation or willpower. Instead, it's something you can 
practice and refine, so that over time, entering flow becomes easier — almost on demand."""
)

st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)

st.markdown("### Two Modes")
c1, c2 = st.columns(2)
with c1:
    st.markdown("**📚 Tutorial**")
    st.markdown("Explains the psychology and science behind each step. Understand _why_ each part matters.")
with c2:
    st.markdown("**⚡ Practical**")
    st.markdown("Strips it down to just the steps. Get to the system fast, learn as you build.")

st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)

st.markdown("### The Three Layers")

st.markdown(
    """<div class="layer-diagram">
  <div class="layer-pill active">① Setup <span style="font-weight:400;color:#6366F1;font-size:0.78rem">&nbsp;one-time</span></div>
  <div class="layer-arrow">→</div>
  <div class="layer-pill">② Session <span style="font-weight:400;color:#888;font-size:0.78rem">&nbsp;every time</span></div>
  <div class="layer-arrow">→</div>
  <div class="layer-pill">③ Life Layer <span style="font-weight:400;color:#888;font-size:0.78rem">&nbsp;ongoing</span></div>
</div>""",
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns([1, 1, 2])
with col1:
    if st.button("Begin → Setup", type="primary", use_container_width=True):
        st.switch_page("pages/1_Setup.py")
with col2:
    if st.session_state.setup_complete:
        if st.button("→ Jump to Session", use_container_width=True):
            st.switch_page("pages/2_Before_Flow.py")

st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)

# ── What the three layers do ──────────────────────────────────────────────────
st.markdown("#### The three layers")

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("**① Setup** *(do once)*")
    st.markdown(
        "Define your personal ritual, build a reward pool, note your natural "
        "work rhythms, and choose your task type. These are the parameters your "
        "session will run on."
    )
with c2:
    st.markdown("**② Session** *(every work block)*")
    st.markdown(
        "Three phases: **Before** prepares your environment and mind. "
        "**During** defines, calibrates, and locks your task. "
        "**After** closes the loop and logs the data."
    )
with c3:
    st.markdown("**③ Life Layer** *(ongoing)*")
    st.markdown(
        "The substrate that makes flow possible — sleep, exercise, information "
        "diet, emotional clarity. Not step-by-step; just the levers that matter."
    )

st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)
st.markdown(
    '<p style="text-align: center; font-size: 0.85rem; color: #8A9BB0; margin-top: 40px;">'
    'Created by <strong>Yiduo Lu</strong> — '
    '<a href="mailto:yl12001@nyu.edu" style="color: #7B9BB5; text-decoration: none;">yl12001@nyu.edu</a>'
    '</p>',
    unsafe_allow_html=True,
)
