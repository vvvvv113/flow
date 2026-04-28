import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import init_page
init_page()
from data.content import CONTENT
from components.citation_card import citation_from_key

if not st.session_state.setup_complete:
    st.warning("Complete Setup first before starting a session.")
    if st.button("→ Go to Setup"):
        st.switch_page("pages/1_Setup.py")
    st.stop()

st.markdown('<span class="step-label">Session — Before Flow</span>', unsafe_allow_html=True)
st.markdown("## Prepare Your Mind & Environment")
st.markdown(
    "These four steps take under 5 minutes. They clear the cognitive and physical "
    "noise that blocks flow from starting."
)
st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ── B1: Emotional State Check ─────────────────────────────────────────────────
st.markdown("### B1 — Park Your Worries")

if st.session_state.mode == "tutorial":
    st.markdown(CONTENT["b1_rationale"])
    citation_from_key("attentional_control")

b1_text = st.text_area(
    "What's on your mind right now? Write down anything competing for your attention — "
    "tasks, worries, things you mustn't forget. Get them out of your head and onto the page.",
    value=st.session_state.b1_worries,
    placeholder=(
        "e.g. Reply to Anna's email / Buy groceries / Nervous about the presentation tomorrow"
    ),
    height=110,
    key="b1_input",
)
st.caption("You don't need to solve these now. Just parking them is enough.")

if st.button("Done — Clear the Deck →", key="b1_continue"):
    st.session_state.b1_worries = b1_text
    st.session_state.b1_done = True
    st.rerun()

if st.session_state.get("b1_done"):
    st.success("✓ Worries parked")

st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ── B2: Environment Check ─────────────────────────────────────────────────────
if st.session_state.get("b1_done"):
    st.markdown("### B2 — Environment Check")

    if st.session_state.mode == "tutorial":
        st.markdown("Your physical environment is not neutral — it's either protecting your attention or leaking it.")
        rationale = CONTENT["b2_rationale"]
        for label, reason in rationale.items():
            st.markdown(f"**{label.capitalize()}:** {reason}")
        st.markdown("")

    env_items = [
        "I'm in a quiet space (or have noise-canceling on)",
        "Notifications are off (phone silent, computer notifications paused)",
        "I have good light",
        "The air is fresh (window open or ventilated room)",
    ]

    checks = list(st.session_state.b2_checks)
    new_checks = []
    for i, item in enumerate(env_items):
        checked = st.checkbox(item, value=checks[i] if i < len(checks) else False, key=f"b2_check_{i}")
        new_checks.append(checked)
    st.session_state.b2_checks = new_checks

    all_checked = all(new_checks)
    if not all_checked:
        st.markdown(
            '<div class="status-warn">Fix what you can before continuing. '
            "Even one unresolved distraction competes for attention throughout the session.</div>",
            unsafe_allow_html=True,
        )

    if st.button("Environment Ready →", key="b2_continue"):
        st.session_state.b2_done = True
        st.rerun()

    if st.session_state.get("b2_done"):
        st.success("✓ Environment checked")

    st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ── B3: Body Scan ─────────────────────────────────────────────────────────────
if st.session_state.get("b2_done"):
    st.markdown("### B3 — Quick Body Scan")

    if st.session_state.mode == "tutorial":
        st.markdown(CONTENT["b3_rationale"])
        citation_from_key("embodied_cognition")

    st.markdown(
        "Take 30 seconds. Scan from head to feet: are you hungry, thirsty, "
        "uncomfortable, tense anywhere?"
    )
    b3_text = st.text_area(
        "Note anything that needs addressing:",
        value=st.session_state.b3_body,
        placeholder="e.g. A bit hungry — will grab something / Back is stiff — will adjust chair",
        height=80,
        key="b3_input",
    )
    st.caption("Address anything you noted before continuing. 60 seconds now saves an hour of distraction.")

    if st.button("Body Ready →", key="b3_continue"):
        st.session_state.b3_body = b3_text
        st.session_state.b3_done = True
        st.rerun()

    if st.session_state.get("b3_done"):
        st.success("✓ Body scan complete")
        st.session_state.before_complete = True
        if st.button("→ Define Your Task", type="primary", key="b3_to_during"):
            st.switch_page("pages/3_During_Flow.py")
