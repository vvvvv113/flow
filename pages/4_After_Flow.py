import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils import init_page
init_page()
from data.content import CONTENT
from components.citation_card import citation_from_key
from components.csv_export import append_session_log, render_download_button

if not st.session_state.setup_complete:
    st.warning("Complete Setup first.")
    if st.button("→ Setup"):
        st.switch_page("pages/1_Setup.py")
    st.stop()

st.markdown('<span class="step-label">Session — After Flow</span>', unsafe_allow_html=True)
st.markdown("## Close the Loop")
st.markdown(
    "Four steps, under 5 minutes. They prevent rumination, reset your state, "
    "and build the data that makes your next session better."
)
st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ── A1: Smart Exit ────────────────────────────────────────────────────────────
st.markdown("### A1 — Smart Exit")

# Black text only tells user what to do; psychology goes in citation card
st.markdown(
    "The best time to stop is **not** when you're exhausted.\n\n"
    "Stop when progress is visible and you still have energy left.\n\n"
    "**Signs it's time to stop:** you've re-read the same sentence twice without it "
    "registering, or you've lost focus more than 3 times in a row."
)

if st.session_state.mode == "tutorial":
    citation_from_key("dopamine_anticipation")

a1_check = st.checkbox(
    "✓ I stopped at a good point — progress visible, energy remaining",
    value=st.session_state.a1_done,
    key="a1_check",
)

if a1_check:
    st.session_state.a1_done = True

if st.session_state.a1_done:
    st.success("✓ Good exit timing")

st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ── A2: Closing Ritual ────────────────────────────────────────────────────────
if st.session_state.a1_done:
    st.markdown("### A2 — Closing Ritual")

    # Black text: what to do only
    st.markdown("This task is done. Write what comes next — so your brain can let it go.")

    if st.session_state.mode == "tutorial":
        citation_from_key("zeigarnik")
        citation_from_key("boundary_theory")

    # Inline sentence-completion UX
    col_prefix, col_input = st.columns([5, 7])
    with col_prefix:
        st.markdown(
            '<span class="sentence-prefix">✓ I completed this task. Next step is</span>',
            unsafe_allow_html=True,
        )
    with col_input:
        a2_text = st.text_input(
            "next_step",
            value=st.session_state.a2_next_step,
            placeholder="type your next action...",
            key="a2_input",
            label_visibility="collapsed",
        )

    if a2_text.strip():
        st.session_state.a2_next_step = a2_text.strip()
        st.markdown(
            f'<div class="status-proceed">Locked: <em>{a2_text.strip()}</em></div>',
            unsafe_allow_html=True,
        )

    st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ── A3: Log & Reflect ─────────────────────────────────────────────────────────
if st.session_state.a1_done and st.session_state.a2_next_step:
    st.markdown("### A3 — Log & Reflect")

    if st.session_state.mode == "tutorial":
        st.markdown(
            "This is where the system gets smarter over time. The data you log here "
            "reveals patterns — which task types you underestimate, what triggers "
            "interruptions, what time of day your flow rate is highest. Patterns "
            "can't be seen from a single session; they emerge from the accumulation."
        )

    task_type = st.session_state.s4_task_type or "generative"

    col1, col2, col3 = st.columns(3)
    with col1:
        a3_difficulty = st.slider(
            "Actual perceived difficulty\n(may differ from your pre-session rating)",
            min_value=1, max_value=10,
            value=st.session_state.d1_difficulty,
            key="a3_diff_slider",
        )
    with col2:
        a3_est = st.number_input(
            "Time you planned (min):",
            min_value=0, max_value=300,
            value=st.session_state.d1_time_adjusted,
            key="a3_est_input",
        )
    with col3:
        a3_actual = st.number_input(
            "Time you actually spent (min):",
            min_value=0, max_value=300,
            value=0,
            key="a3_actual_input",
        )

    a3_flow = st.radio(
        "Did you enter flow?",
        ["Yes", "Partial", "No"],
        index=0,
        horizontal=True,
        key="a3_flow_radio",
    )

    a3_interruptions: list = []
    if a3_flow in ("Partial", "No"):
        a3_interruptions = st.multiselect(
            "What got in the way?",
            [
                "Phone notifications",
                "Mind wandering",
                "External interruption",
                "Task was too hard",
                "Task was too easy / boring",
                "Physical discomfort",
                "Other",
            ],
            key="a3_interruptions_select",
        )

    # Inline identity-statement UX
    st.markdown("")
    id_col_prefix, id_col_input = st.columns([4, 7])
    with id_col_prefix:
        st.markdown(
            '<span class="sentence-prefix">Today I was someone who</span>',
            unsafe_allow_html=True,
        )
    with id_col_input:
        a3_identity = st.text_input(
            "identity",
            placeholder="finished what I started / pushed through / showed up",
            key="a3_identity_input",
            label_visibility="collapsed",
        )

    if st.session_state.mode == "tutorial" and CONTENT["a3_insights"].get(task_type):
        st.markdown("")
        st.markdown("**Possible patterns you may find as you record over time:**")
        for insight in CONTENT["a3_insights"][task_type]:
            st.markdown(f"- {insight}")

    st.markdown("")
    col_save, col_text = st.columns([1, 1])
    with col_save:
        if st.button("Save Pomodoro ✓", type="primary", key="a3_save"):
            append_session_log(
                difficulty=a3_difficulty,
                est=int(a3_est),
                actual=int(a3_actual),
                flow_success=a3_flow,
                interruptions=a3_interruptions,
                identity=a3_identity,
            )
            st.session_state.after_complete = True
            st.rerun()

    if st.session_state.session_log:
        render_download_button()

        # "Copy all as text" for direct Google Sheets paste
        with col_text:
            log = st.session_state.session_log
            headers = list(log[0].keys())
            lines = ["\t".join(headers)]
            for row in log:
                lines.append("\t".join(str(row.get(h, "")) for h in headers))
            st.code("\n".join(lines), language=None)
            st.caption("Select all → copy → paste directly into Google Sheets")

    if st.session_state.after_complete:
        st.success(
            f"✓ Session saved. {len(st.session_state.session_log)} Pomodoro(s) logged."
        )

    st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)


# ── After save: task complete or another Pomodoro? ────────────────────────────
if st.session_state.after_complete:
    st.markdown("### Is this task complete?")

    col_complete, col_another = st.columns(2)
    with col_complete:
        if st.button("✓ Yes, task complete — go to Recovery", type="primary", use_container_width=True, key="task_complete_btn"):
            st.session_state.task_complete = True
            st.rerun()
    with col_another:
        if st.button("▶ Start another Pomodoro for this task", use_container_width=True, key="another_pomo_btn"):
            next_step = st.session_state.a2_next_step.strip()
            # Clear all task (during-flow) settings
            task_defaults = {
                "d1_action": "",
                "d1_difficulty": 7,
                "d1_time_raw": 45,
                "d1_time_known": False,
                "d1_time_adjusted": 45,
                "d1_status": "pending",
                "d1_plan_a_choice": None,
                "d1_plan_a_detail": "",
                "d1_sticky_text": "",
                "d1_step": 1,
                "d1_pomodoro_done": False,
                "during_complete": False,
            }
            for key, val in task_defaults.items():
                st.session_state[key] = val
            # Clear after-flow state
            for key in ["a1_done", "a2_next_step", "after_complete", "task_complete"]:
                st.session_state[key] = False if key != "a2_next_step" else ""
            # Pre-fill task goal from previous "next step"
            if next_step:
                st.session_state.d1_action = next_step
            st.switch_page("pages/3_During_Flow.py")


# ── A4: Recovery ──────────────────────────────────────────────────────────────
if st.session_state.get("task_complete"):
    st.markdown("<hr class='soft-divider'>", unsafe_allow_html=True)
    st.markdown("### A4 — Recovery")

    if st.session_state.mode == "tutorial":
        st.markdown(
            "Recovery is not wasted time — it's when consolidation happens. "
            "The default mode network integrates the session's output into long-term memory. "
            "The quality of your recovery determines the quality of your next session."
        )
    st.markdown(
        "Take a genuine break: walk, eat, rest. "
        "Avoid screens and fragmented information. Scrolling doesn't count as rest."
    )

    big_reward = st.session_state.s2_big_rewards.strip()
    if big_reward:
        first_big = big_reward.splitlines()[0].strip()
        st.markdown(
            f'<div class="status-proceed">'
            f"🎉 <strong>Task complete reward:</strong> {first_big}"
            f"</div>",
            unsafe_allow_html=True,
        )

    st.markdown("")
    col_a, col_b = st.columns([1, 1])
    with col_a:
        if st.button("→ Life Layer", key="to_life"):
            st.switch_page("pages/5_Life_Layer.py")
    with col_b:
        if st.button("→ Start a New Task Session", key="new_session"):
            for key in [
                "b1_worries", "b2_checks", "b3_body", "b4_done", "before_complete",
                "d1_action", "d1_difficulty", "d1_time_raw", "d1_time_known",
                "d1_time_adjusted", "d1_status", "d1_plan_a_choice", "d1_plan_a_detail",
                "d1_sticky_text", "d1_step", "during_complete",
                "a1_done", "a2_next_step", "after_complete", "task_complete",
            ]:
                defaults = {
                    "b2_checks": [False, False, False, False],
                    "d1_difficulty": 7, "d1_time_raw": 45, "d1_time_adjusted": 45,
                    "d1_status": "pending", "d1_step": 1,
                }
                st.session_state[key] = defaults.get(
                    key,
                    "" if isinstance(st.session_state.get(key, ""), str) else False,
                )
            st.switch_page("pages/2_Before_Flow.py")
