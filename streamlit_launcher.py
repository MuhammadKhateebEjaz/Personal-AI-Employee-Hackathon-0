import streamlit as st
import os
import sys

st.set_page_config(page_title="Personal AI Employee", layout="wide")

st.title("💼 Personal AI Employee Hackathon")
st.write("Welcome! This is your ready-to-run Streamlit interface for the AI Employee system.")

# Check if main app exists
if not os.path.exists("main_app.py"):
    st.error("❌ main_app.py not found! Please make sure it's in the same folder.")
else:
    st.success("✅ main_app.py found. You can launch it below!")

    if st.button("🚀 Launch AI Employee App"):
        st.write("Launching main_app.py ...")
        # Run main_app.py in a separate process
        os.system(f"{sys.executable} main_app.py")