import os
import runpy
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="One-click job apply", page_icon="📧")

# Copy secrets (set in the hosting dashboard) into environment variables.
for key in ("GMAIL_ADDRESS", "GMAIL_APP_PASSWORD", "ANTHROPIC_API_KEY"):
    try:
        if key in st.secrets:
            os.environ[key] = str(st.secrets[key])
    except Exception:
        pass

# Simple lock: only people who know APP_PASSWORD can open the app.
lock = os.environ.get("APP_PASSWORD")
try:
    lock = str(st.secrets["APP_PASSWORD"]) if "APP_PASSWORD" in st.secrets else lock
except Exception:
    pass

if lock and not st.session_state.get("unlocked"):
    st.title("🔒 Job apply")
    entered = st.text_input("Password", type="password")
    if entered:
        if entered == lock:
            st.session_state["unlocked"] = True
            st.rerun()
        else:
            st.error("Wrong password.")
    st.stop()
if not lock and os.environ.get("REQUIRE_LOCK"):
    st.error("No APP_PASSWORD is set, so the app is locked.")
    st.stop()

# The original app calls set_page_config again, so turn that call off.
st.set_page_config = lambda *a, **k: None
runpy.run_path(str(Path(__file__).parent / "apply_app.py"), run_name="__main__")