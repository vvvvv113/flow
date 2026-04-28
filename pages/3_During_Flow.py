import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import init_page
init_page()
from data.content import CONTENT
from components.citation_card import citation_from_key
from components.sticky_note import render_sticky_note

if not st.session_state.setup_complete:
    st.warning("Complete Setup first.")
    if st.button("→ Setup"):
        st.switch_page("pages/1_Setup.py")
    st.stop()

if not st.session_state.before_complete:
    st.warning("Complete Before Flow first.")
    if st.button("→ Before Flow"):
        st.switch_page("pages/2_Before_Flow.py")
    st.stop()

st.markdown('<span class="step-label">Session — During Flow</span>', unsafe_allow_html=True)
st.markdown("## Define, Calibrate & Lock Your Task")
st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)

task_type = st.session_state.s4_task_type or "generative"
type_label = CONTENT["s4_descriptions"][task_type]["label"]


# ── STEP 1: Define Task ───────────────────────────────────────────────────────
st.markdown("### Step 1 — Define Your Task")

if st.session_state.mode == "tutorial":
    st.markdown(
        "The format matters: **action verb + quantity**. Not \"work on essay\" but "
        "\"write the first 400 words.\" "
    )
    citation_from_key("task_switching")
    st.markdown(f"**Examples for {type_label} tasks:**")
    for ex in CONTENT["step1_examples"][task_type]:
        st.markdown(f"- *{ex}*")
else:
    st.caption(CONTENT["step1_format"])
    st.caption(f"e.g. *{CONTENT['step1_examples'][task_type][0]}*")

d1_action = st.text_input(
    "Your task (action + quantity — leave time blank for now):",
    value=st.session_state.d1_action,
    placeholder=f"e.g. {CONTENT['step1_examples'][task_type][0].split('—')[0].strip()}",
    key="d1_action_input",
)

if st.button("Next — Calibrate Difficulty →", key="step1_next"):
    if d1_action.strip():
        st.session_state.d1_action = d1_action.strip()
        st.session_state.d1_step = 2
        st.rerun()
    else:
        st.warning("Describe your task before continuing.")

if st.session_state.d1_step >= 2 and st.session_state.d1_action:
    st.success(f"✓ Task: *{st.session_state.d1_action}*")

st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ── STEP 2: Calibrate Difficulty ──────────────────────────────────────────────
if st.session_state.d1_step >= 2:
    st.markdown("### Step 2 — Calibrate Difficulty & Time")

    if st.session_state.mode == "tutorial":
        st.markdown(
            "Flow requires a specific difficulty window. Too easy and your attention "
            "wanders. Too hard and you freeze. The sweet spot is roughly 7/10 — "
            "challenging enough to hold your interest, achievable enough to sustain momentum."
        )
        rows = []
        for d_range, label, note in CONTENT["difficulty_table"]:
            highlight = "highlight" if "Sweet" in label else ""
            rows.append(
                f"<tr class='{highlight}'>"
                f"<td><strong>{d_range}</strong></td>"
                f"<td>{label}</td>"
                f"<td>{note}</td></tr>"
            )
        st.markdown(
            "<table class='diff-table'>"
            "<thead><tr><th>Rating</th><th>Zone</th><th>Guidance</th></tr></thead>"
            "<tbody>" + "".join(rows) + "</tbody></table>",
            unsafe_allow_html=True,
        )
        st.markdown("")

    col_diff, col_time = st.columns([1, 1])
    with col_diff:
        difficulty = st.slider(
            "How challenging does this task feel? (1 = trivial, 10 = overwhelming)",
            min_value=1, max_value=10,
            value=st.session_state.d1_difficulty,
            key="d1_diff_slider",
        )
    with col_time:
        time_raw = st.number_input(
            "Time estimate (minutes):",
            min_value=1, max_value=300,
            value=st.session_state.d1_time_raw,
            step=5,
            key="d1_time_input",
        )

    time_known = st.checkbox(
        "I have data for similar tasks (use my estimate as-is, no buffer)",
        value=st.session_state.d1_time_known,
        key="d1_time_known_check",
    )

    # ── Time adjustment logic ─────────────────────────────────────────────────
    # Plan A (difficulty < 6): task is familiar → no buffer, user knows the timing
    # Otherwise: apply 1.5x buffer unless time_known is checked
    if difficulty < 6:
        # Task is too easy → user is familiar with it → raw time is reliable
        adjusted = int(time_raw)
    elif time_known:
        adjusted = int(time_raw)
    else:
        adjusted = int(time_raw * 1.5)
        if st.session_state.mode == "tutorial":
            st.caption(
                f"Adjusted estimate: **{adjusted} min** (×1.5 buffer — "
                "novel tasks are almost always underestimated)"
            )
        else:
            st.caption(f"Adjusted estimate: **{adjusted} min** (×1.5 buffer)")

    # ── Classify ──────────────────────────────────────────────────────────────
    if difficulty >= 9 or adjusted > 90:
        status = "too_hard"
    elif adjusted < 15:
        status = "too_short"
    elif difficulty < 6:
        status = "plan_a"
    else:
        status = "proceed"

    plan_a_detail = ""  # default

    # ── Branch UI ─────────────────────────────────────────────────────────────
    if status == "too_hard":
        st.markdown(
            '<div class="status-error">'
            "<strong>This task is too large for one flow session.</strong> "
            "Break it into subtasks — aim for under 90 minutes. "
            "Go back to Step 1 and redefine."
            "</div>",
            unsafe_allow_html=True,
        )
        if st.session_state.mode == "tutorial":
            st.markdown(
                "Overwhelm blocks flow at the neurological level — the threat response "
                "competes directly with the focused attention network. "
                "The fix isn't willpower; it's a smaller task."
            )
        if st.button("← Redefine Task", key="back_to_step1_hard"):
            st.session_state.d1_step = 1
            st.session_state.d1_action = ""
            st.rerun()

    elif status == "too_short":
        st.markdown(
            '<div class="status-warn">'
            "<strong>Under 15 minutes isn't worth entering flow for.</strong> "
            "It takes 10–15 minutes just to ramp up — you'd surface before the payoff. "
            "Do this in a fragmented moment, or combine it with a related task."
            "</div>",
            unsafe_allow_html=True,
        )

    elif status == "plan_a":
        st.markdown(
            '<div class="status-info">'
            "<strong>This task feels too easy.</strong> Easy tasks lose your attention — "
            "raise the stakes before entering flow."
            "</div>",
            unsafe_allow_html=True,
        )
        st.markdown("**Adjustment Plan A** — choose one:")

        plan_a_data = CONTENT["plan_a"][task_type]
        plan_a_choice = st.radio(
            "How will you increase the challenge?",
            options=["Compress time (-15%)", "Raise quality standard", "Add a constraint"],
            key="plan_a_choice_radio",
        )

        if plan_a_choice == "Compress time (-15%)":
            new_adjusted = int(adjusted * 0.85)
            st.markdown(
                f'<div class="status-info">'
                f"New target: <strong>{new_adjusted} min</strong> (was {adjusted} min)"
                f"</div>",
                unsafe_allow_html=True,
            )
            st.caption(f"*{plan_a_data['time']}*")
            adjusted = new_adjusted
            plan_a_detail = ""  # time compression: no annotation on sticky note

        elif plan_a_choice == "Raise quality standard":
            st.caption(f"Example: *{plan_a_data['quality']}*")
            plan_a_detail = st.text_input(
                "Describe your quality standard:",
                placeholder=plan_a_data["quality"],
                key="plan_a_quality_input",
            )

        else:  # Add a constraint
            st.caption(f"Example: *{plan_a_data['constraint']}*")
            plan_a_detail = st.text_input(
                "Describe your constraint:",
                placeholder=plan_a_data["constraint"],
                key="plan_a_constraint_input",
            )

        st.session_state.d1_plan_a_choice = plan_a_choice
        st.session_state.d1_plan_a_detail = plan_a_detail
        status = "proceed"

    if status == "proceed":
        if st.session_state.mode == "tutorial":
            citation_from_key("dopamine")
        st.markdown(
            '<div class="status-proceed">'
            "✓ Good calibration — difficulty is in the flow zone. Proceed to Step 3."
            "</div>",
            unsafe_allow_html=True,
        )
        if st.button("Next — Lock Target →", key="step2_next", type="primary"):
            st.session_state.d1_difficulty = difficulty
            st.session_state.d1_time_raw = time_raw
            st.session_state.d1_time_known = time_known
            st.session_state.d1_time_adjusted = adjusted
            st.session_state.d1_plan_a_detail = plan_a_detail
            st.session_state.d1_status = "proceed"
            st.session_state.d1_step = 3
            st.rerun()

    st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ── STEP 3: Sticky Note ───────────────────────────────────────────────────────
if st.session_state.d1_step >= 3 and st.session_state.d1_status == "proceed":
    st.markdown("### Step 3 — Lock Your Target")

    if st.session_state.mode == "tutorial":
        st.markdown(
            "The sticky note is a commitment device. Writing it physically "
            "anchors the target and prevents scope creep mid-session."
        )

    action = st.session_state.d1_action
    time_adj = st.session_state.d1_time_adjusted
    detail = st.session_state.d1_plan_a_detail

    # Format: task — time  (+ [constraint/quality] if set)
    sticky_text = f"{action} — {time_adj}min"
    if detail and detail.strip():
        sticky_text += f"\n[{detail.strip()}]"
    st.session_state.d1_sticky_text = sticky_text.replace("\n", " ")

    st.markdown("**Write this on a physical sticky note and place it where you can see it:**")

    st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)
    render_sticky_note(sticky_text.replace("\n", "<br>"))

    if st.session_state.mode == "tutorial":
        ref = CONTENT["sticky_examples"].get(task_type, "")
        # if ref:
        #     st.caption(f"Reference format: *{ref}*")


    # ── One task · One screen · One sound (yellow focus box) ──────────────────
    st.markdown(
        '<div class="focus-box">'
        '<div class="focus-headline">One task &nbsp;·&nbsp; One screen &nbsp;·&nbsp; One sound</div>'
        '<p>🎵 <a href="https://mynoise.net/NoiseMachines/whiteNoiseGenerator.php" target="_blank"><strong>Pink noise / White noise</strong></a>'
        " — reading, writing &amp; deep thinking</p>"
        '<p>🎵 <a href="https://mynoise.net/NoiseMachines/stormSoundGenerator.php" target="_blank"><strong>Natural noise (storm)</strong></a>'
        " — ambient background</p>"
        "</div>",
        unsafe_allow_html=True,
    )

    # ── Execute Your Ritual (moved from B4) ───────────────────────────────────
    ritual = st.session_state.s1_ritual or "your ritual"
    st.markdown(
        f'<div class="status-info"><strong>Your ritual:</strong> {ritual}</div>',
        unsafe_allow_html=True,
    )
    st.markdown("Do it now. Fully. Don't rush it.")
    st.checkbox("✓ I've completed my ritual", key="d1_ritual_check")
    st.markdown("")

    col_clock, col_start = st.columns([1, 2])
    with col_clock:
        st.markdown(
            f'<div class="digital-clock">{time_adj:02d}:00</div>',
            unsafe_allow_html=True,
        )
    with col_start:
        st.markdown(
            '<a href="https://pomofocus.io" target="_blank" class="start-timer-btn">'
            "▶ Start Pomodoro — pomofocus.io"
            "</a>",
            unsafe_allow_html=True,
        )

    st.markdown("")
    if st.button(
        "✓ Pomodoro done — go to Feedback",
        type="primary",
        use_container_width=True,
        key="pomo_done_btn",
    ):
        st.session_state.d1_pomodoro_done = True
        st.session_state.during_complete = True
        st.rerun()

    # ── D3: Feedback Loop (revealed after Pomodoro done) ──────────────────────
    if st.session_state.get("d1_pomodoro_done"):
        st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)
        st.markdown("### D3 — Feedback Loop")

        if st.session_state.mode == "tutorial":
            st.markdown(CONTENT["d3_intro"])
            st.markdown("")
            st.markdown(CONTENT["d3_mechanism_1"])
            citation_from_key("dopamine_completion")
            st.markdown("")
            st.markdown(CONTENT["d3_mechanism_2"])
            citation_from_key("variable_ratio")
            st.markdown("")
            st.markdown(CONTENT["d3_mechanism_3"])
            citation_from_key("identity_habits")
            st.markdown("")
            st.markdown(CONTENT["d3_tutorial_break"])
            citation_from_key("dmn")
        else:
            for bullet in CONTENT["d3_bullets"]:
                st.markdown(f"- {bullet}")

        reward_list = [
            r.strip()
            for r in st.session_state.s2_small_rewards.splitlines()
            if r.strip()
        ]
        if reward_list:
            import random
            if st.button("🎲 Draw a random reward", key="random_reward"):
                st.session_state["_random_reward"] = random.choice(reward_list)
            if st.session_state.get("_random_reward"):
                st.markdown(
                    f'<div class="status-info"><strong>Your reward:</strong> {st.session_state["_random_reward"]}</div>',
                    unsafe_allow_html=True,
                )

        st.markdown("")
        if st.button("→ Go to After Flow", type="primary", use_container_width=True, key="to_after_flow"):
            st.switch_page("pages/4_After_Flow.py")
