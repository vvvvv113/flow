import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import init_page
init_page()
from data.content import CONTENT
from components.citation_card import citation_from_key

st.markdown('<span class="step-label">Setup Layer — one time</span>', unsafe_allow_html=True)
st.markdown("## Build Your Flow System")
st.markdown(
    "Complete these four steps once. They become the parameters every session runs on."
)
st.markdown(
    '<div class="in-memory-warn">⚠ These settings live in your browser session. '
    'Refreshing the page will reset them.</div>',
    unsafe_allow_html=True,
)

st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ── S1: Personal Ritual ───────────────────────────────────────────────────────
st.markdown("### S1 — Your Personal Entry Ritual")

if st.session_state.mode == "tutorial":
    st.markdown(
        "A ritual is a short, repeatable sequence that signals to your brain: "
        "**deep work is starting now**."
    )
    citation_from_key("conditioned_cue")

preset_options = [
    "3 deep breaths",
    "Write today's date + intention",
    "Put phone in drawer",
    "Custom...",
]
s1_preset = st.radio(
    "Choose a ritual (or write your own):",
    preset_options,
    key="s1_radio",
)

if s1_preset == "Custom...":
    custom = st.text_input(
        "Describe your ritual:",
        value=st.session_state.s1_ritual if st.session_state.s1_ritual not in preset_options else "",
        placeholder="e.g. Make a cup of tea, sit down, open notebook",
        key="s1_custom_input",
    )
    ritual_value = custom
else:
    ritual_value = s1_preset

if st.button("Save Ritual →", key="s1_continue"):
    if ritual_value.strip():
        st.session_state.s1_ritual = ritual_value.strip()
        st.session_state.s1_done = True
        st.rerun()
    else:
        st.warning("Please describe your ritual before continuing.")

if st.session_state.s1_done:
    st.success(f"✓ Ritual saved: *{st.session_state.s1_ritual}*")

st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ── S2: Reward Pool ───────────────────────────────────────────────────────────
if st.session_state.s1_done:
    st.markdown("### S2 — Your Reward Pool")

    if st.session_state.mode == "tutorial":
        st.markdown(
            "Rewards don't just make you feel good — they sustain motivation. A **small reward** "
            "after each Pomodoro gives your dopamine system a regular signal that effort "
            "is paying off. A **big reward** at task completion closes the loop. "
            "random selection of rewards is particularly effective "
            "at sustaining engagement."
        )

    st.markdown("**Small rewards** — one reward per line, taken after each Pomodoro:")
    s2_small = st.text_area(
        "Small rewards:",
        value=st.session_state.s2_small_rewards,
        placeholder="Drink water\nStretch for 2 minutes\nLook out the window\nStep outside briefly",
        height=110,
        key="s2_small_input",
        label_visibility="collapsed",
    )

    st.markdown("**Big reward** — for completing the full task:")
    s2_big = st.text_area(
        "Big reward:",
        value=st.session_state.s2_big_rewards,
        placeholder="Listen to your favourite song\nHave a snack\nWatch one short video",
        height=80,
        key="s2_big_input",
        label_visibility="collapsed",
    )

    if st.button("Save Rewards →", key="s2_continue"):
        # Use default values if user didn't modify the fields
        small_rewards = s2_small.strip() if s2_small.strip() else "Drink water\nStretch for 2 minutes\nLook out the window\nStep outside briefly"
        big_rewards = s2_big.strip() if s2_big.strip() else "Listen to your favourite song\nHave a snack\nWatch one short video"
        
        st.session_state.s2_small_rewards = small_rewards
        st.session_state.s2_big_rewards = big_rewards
        st.session_state.s2_done = True
        st.rerun()

    if st.session_state.s2_done:
        n_small = len([r for r in st.session_state.s2_small_rewards.splitlines() if r.strip()])
        st.success(f"✓ Reward pool saved ({n_small} small reward{'s' if n_small != 1 else ''})")

    st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ── S3: Natural Work Rhythms ──────────────────────────────────────────────────
if st.session_state.s2_done:
    st.markdown("### S3 — Your Natural Work Rhythms")

    if st.session_state.mode == "tutorial":
        st.markdown(
            "Not all cognitive work requires the same resources, and your alertness "
            "level varies throughout the day. Generative work (writing, creating) tends "
            "to benefit most from peak alertness. Comprehension and review can often be "
            "done in moderate alertness windows. Knowing your rhythms lets you schedule "
            "the right task type at the right time."
        )

    s3_text = st.text_area(
        "When do you feel most alert? What work types suit different times of day?",
        value=st.session_state.s3_peak_hours,
        placeholder=(
            "e.g. 9–11am: best for writing and creative work.\n"
            "2–4pm: okay for reviewing and editing.\n"
            "After 5pm: avoid generative tasks."
        ),
        height=120,
        key="s3_input",
    )

    if st.button("Save Rhythms →", key="s3_continue"):
        # Use default values if user didn't modify the field
        rhythms = s3_text.strip() if s3_text.strip() else "9–11am: best for writing and creative work.\n2–4pm: okay for reviewing and editing.\nAfter 5pm: avoid generative tasks."
        
        st.session_state.s3_peak_hours = rhythms
        st.session_state.s3_done = True
        st.rerun()

    if st.session_state.s3_done:
        st.success("✓ Work rhythms saved")

    st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ── S4: Task Type ─────────────────────────────────────────────────────────────
if st.session_state.s3_done:
    st.markdown("### S4 — Default Task Type")

    if st.session_state.mode == "tutorial":
        st.markdown(
            "Different task types require different mental modes — and different "
            "strategies when calibrating difficulty. Choose the type that describes "
            "most of your work. You can always change this when starting a session."
        )

        rows = []
        for key, info in CONTENT["s4_descriptions"].items():
            ex = ", ".join(info["examples"])
            rows.append(
                f"<tr><td><strong>{info['label']}</strong></td>"
                f"<td>{info['tagline']}</td>"
                f"<td style='color:#666;font-size:0.85rem'>{ex}</td></tr>"
            )
        table_html = (
            "<table class='diff-table'>"
            "<thead><tr><th>Type</th><th>Orientation</th><th>Examples</th></tr></thead>"
            "<tbody>" + "".join(rows) + "</tbody></table>"
        )
        st.markdown(table_html, unsafe_allow_html=True)
        st.markdown("")

    type_labels = {
        "Generative":     "generative",
        "Refinement":     "refinement",
        "Comprehension":  "comprehension",
        "Problem-solving":"problem_solving",
    }
    current_label = next(
        (k for k, v in type_labels.items() if v == st.session_state.s4_task_type),
        list(type_labels.keys())[0],
    )
    s4_choice = st.radio(
        "Your primary task type:",
        list(type_labels.keys()),
        index=list(type_labels.keys()).index(current_label),
        key="s4_radio",
    )

    if st.session_state.mode == "practical":
        desc = CONTENT["s4_descriptions"][type_labels[s4_choice]]
        st.caption(desc["tagline"])

    if st.button("Complete Setup ✓", key="s4_complete", type="primary"):
        st.session_state.s4_task_type = type_labels[s4_choice]
        st.session_state.setup_complete = True
        st.rerun()

    if st.session_state.setup_complete:
        st.success(
            f"✓ Setup complete. Task type: **{s4_choice}**. "
            "Head to **Before Flow** when you're ready to start a session."
        )
        if st.button("→ Start Session (Before Flow)", type="primary"):
            st.switch_page("pages/2_Before_Flow.py")
