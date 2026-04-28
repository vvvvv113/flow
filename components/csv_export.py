import streamlit as st
import pandas as pd
from datetime import date


def append_session_log(
    difficulty: int,
    est: int,
    actual: int,
    flow_success: str,
    interruptions: list,
    identity: str,
) -> None:
    record = {
        "date":                 str(date.today()),
        "task_type":            st.session_state.get("s4_task_type", ""),
        "task_description":     st.session_state.get("d1_action", ""),
        "difficulty_rating":    difficulty,
        "time_estimated_min":   est,
        "time_actual_min":      actual,
        "flow_success":         flow_success.lower(),
        "interruption_reasons": "|".join(interruptions),
        "identity_note":        identity,
        "sticky_note_text":     st.session_state.get("d1_sticky_text", ""),
    }
    st.session_state.session_log.append(record)


def render_download_button() -> None:
    log = st.session_state.get("session_log", [])
    if not log:
        return
    df = pd.DataFrame(log)
    csv_bytes = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download session log as CSV",
        data=csv_bytes,
        file_name="flow_sessions.csv",
        mime="text/csv",
    )
