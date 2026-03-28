import streamlit as st
import subprocess
import os
import sys
import threading
import time

st.set_page_config(page_title="AI Employee Dashboard", layout="wide")
st.title("🤖 Personal AI Employee - Advanced Dashboard")

# --- Helper Functions ---
def run_script(script_path):
    """Run a Python script in background"""
    if os.path.exists(script_path):
        try:
            subprocess.Popen([sys.executable, script_path])
            st.success(f"✅ {script_path} started!")
        except Exception as e:
            st.error(f"❌ Failed to start {script_path}: {e}")
    else:
        st.error(f"❌ {script_path} not found!")

def tail_logs(file_path, lines=20):
    """Get last n lines from log file"""
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            all_lines = f.readlines()
        return "".join(all_lines[-lines:])
    else:
        return "⚠️ Log file not found!"

# --- Sections ---
st.header("🚀 System Control")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Start AI Employee System"):
        run_script("scripts/start_system.py")

with col2:
    if st.button("Stop AI Employee System"):
        st.warning("⚠️ Stop functionality not implemented yet!")  # Optional: implement later

with col3:
    if st.button("Restart System"):
        run_script("scripts/start_system.py")

# --- Gmail & WhatsApp ---
st.header("📧 Gmail & WhatsApp Watchers")

if st.button("Start Gmail Watcher"):
    run_script("scripts/gmail_watcher.py")

if st.button("Start WhatsApp Watcher"):
    run_script("scripts/whatsapp_watcher.py")

# --- Scheduler ---
st.header("⏱️ Scheduler Tasks")

if st.button("Start Scheduler"):
    run_script("scripts/scheduler.py")

# --- Logs Viewer ---
st.header("📄 System Logs")
log_file = "logs/system.log"
if st.button("Refresh Logs"):
    logs = tail_logs(log_file, lines=50)
    st.text_area("Last 50 log lines", logs, height=300)

# --- Manual Script Runner ---
st.header("🛠️ Run Any Script Manually")
script_input = st.text_input("Python script path (e.g., scripts/my_script.py)")
if st.button("Run Script"):
    run_script(script_input)

# --- Real-time AI Responses Panel ---
st.header("💬 AI Responses")
st.info("Any AI responses from your system will appear here in real-time.")
ai_response_file = "logs/ai_responses.log"

def refresh_ai_responses():
    while True:
        if os.path.exists(ai_response_file):
            with open(ai_response_file, 'r') as f:
                responses = f.read()
            placeholder.text(responses)
        time.sleep(3)

placeholder = st.empty()
threading.Thread(target=refresh_ai_responses, daemon=True).start()