import streamlit as st
import os
import json
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load system prompt
with open("prompts/testcase_prompt.txt", "r") as f:
    SYSTEM_PROMPT = f.read()

st.set_page_config(page_title="AI Test Case Generator", layout="centered")
st.title("AI Agent for Automated Test Case Generation")

st.write("Enter a software requirement below to generate test cases.")

# Input text area for requirement
requirement_input = st.text_area("Software Requirement", height=200, placeholder="e.g., 'As a user, I should be able to log in using my email and password so that I can access my dashboard and manage my account.'")

if st.button("Generate Test Cases"):
    if requirement_input:
        with st.spinner("Generating test cases..."):
            try:
                model = genai.GenerativeModel("gemini-2.0-flash")
                prompt = f"{SYSTEM_PROMPT}\n\nRequirement:\n{requirement_input}"
                response = model.generate_content(prompt)
                raw_output = response.text.strip()

                test_cases = json.loads(raw_output)
                st.success("Test Cases Generated!")
                st.json(test_cases)
           
            except Exception as e:
                st.error(f"An error occurred: {e}")
    else:
        st.warning("Please enter a software requirement.")
