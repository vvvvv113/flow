import streamlit as st
import os


def init_page() -> None:
    """Call at the top of every page. Must be the very first Streamlit call."""
    st.set_page_config(
        page_title="Flow",
        page_icon="🌊",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    _load_css()
    _init_session_state()
    _render_sidebar()


def _load_css() -> None:
    css_path = os.path.join(os.path.dirname(__file__), "styles", "main.css")
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def _init_session_state() -> None:
    DEFAULTS = {
        "mode": "tutorial",
        # Setup
        "s1_ritual": "",
        "s2_small_rewards": "",
        "s2_big_rewards": "",
        "s3_peak_hours": "",
        "s4_task_type": None,
        "s1_done": False,
        "s2_done": False,
        "s3_done": False,
        "setup_complete": False,
        # Before flow
        "b1_done": False,
        "b1_worries": "",
        "b2_done": False,
        "b2_checks": [False, False, False, False],
        "b3_done": False,
        "b3_body": "",
        "b4_done": False,
        "before_complete": False,
        # During flow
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
        # After flow
        "a1_done": False,
        "a2_next_step": "",
        "after_complete": False,
        # After flow
        "task_complete": False,
        # Log
        "session_log": [],
    }
    for key, value in DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = value


def _render_sidebar() -> None:
    with st.sidebar:
        st.markdown("## Flow")

        mode_choice = st.radio(
            "Mode",
            options=["Tutorial", "Practical"],
            index=0 if st.session_state.mode == "tutorial" else 1,
            key="mode_radio",
        )
        st.session_state.mode = mode_choice.lower()

        badge = "tutorial" if st.session_state.mode == "tutorial" else "practical"
        st.markdown(
            f'<div class="mode-badge {badge}">{mode_choice}</div>',
            unsafe_allow_html=True,
        )

        st.markdown("---")
        st.markdown('<p class="sidebar-section-label">Navigate</p>', unsafe_allow_html=True)

        st.page_link("pages/0_Welcome.py", label="Welcome")
        st.page_link("pages/1_Setup.py", label="Setup")
        st.page_link("pages/2_Before_Flow.py", label="Each Session")
        st.page_link("pages/2_Before_Flow.py", label="    ↳ Before Flow")
        st.page_link("pages/3_During_Flow.py", label="    ↳ During Flow")
        st.page_link("pages/4_After_Flow.py", label="    ↳ After Flow")
        st.page_link("pages/5_Life_Layer.py", label="Life Layer")

        st.markdown("---")
        st.markdown('<p class="sidebar-section-label">Progress</p>', unsafe_allow_html=True)

        def _p(label: str, done: bool) -> str:
            cls = "progress-item done" if done else "progress-item"
            return f'<div class="{cls}"><span class="dot"></span>{label}</div>'

        st.markdown(
            _p("Setup", st.session_state.setup_complete)
            + _p("Before Flow", st.session_state.before_complete)
            + _p("During Flow", st.session_state.during_complete)
            + _p("After Flow", st.session_state.after_complete),
            unsafe_allow_html=True,
        )

        st.markdown("---")
        st.caption("Refreshing the page resets your session.")
        st.markdown(
            '<p style="font-size: 0.75rem; color: #8A9BB0; margin-top: 16px;">'
            'Created by <strong>Yiduo Lu</strong><br>'
            '<a href="mailto:yl12001@nyu.edu" style="color: #7B9BB5; text-decoration: none; font-size: 0.75rem;">yl12001@nyu.edu</a>'
            '</p>',
            unsafe_allow_html=True,
        )
