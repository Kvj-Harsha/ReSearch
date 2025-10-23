# frontend/app.py
import streamlit as st
from backend.main import run_system

st.title("Re-Search: Dynamic AI Literature Assistant")
topic = st.text_input("Enter your research topic:")
if st.button("Analyze"):
    st.write(run_system(topic))
