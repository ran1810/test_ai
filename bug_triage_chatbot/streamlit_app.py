import streamlit as st
import sys
import os

# Add the app directory to the Python path to import triage.py
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from triage import classify_severity, recommend_team

st.set_page_config(page_title="Bug Triage Chatbot", layout="centered")
st.title("Bug Triage Chatbot")

st.write("Enter a bug description below to get its severity and recommended team.")

# Input text area for bug description
bug_description = st.text_area("Bug Description", height=150, placeholder="e.g., 'Login button not working on homepage after recent update.'")

if st.button("submit"):
    if bug_description:
        with st.spinner("Triaging bug..."):
            severity = classify_severity(bug_description)
            team = recommend_team(bug_description)

        st.success("Triage Complete!")
        st.markdown(f"**Severity:** {severity}")
        st.markdown(f"**Recommended Team:** {team}")
    else:
        st.warning("Please enter a bug description.")

