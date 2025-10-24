import streamlit as st
import os
import json
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load system prompt
with open("prompts/product_suggestion_prompt.txt", "r") as f:
    SYSTEM_PROMPT = f.read()

st.set_page_config(page_title="AI Product Suggestion Generator", layout="centered")
st.title("AI Agent for Automated Product Suggestions")

st.write("Enter a product requirement below to generate suggestions.")

# Input text area for requirement
requirement_input = st.text_area("Product Requirement", height=200, placeholder="e.g., 'As a user, I should be able to log in using my email and password so that I can access my dashboard and manage my account.'")

if st.button("Generate Suggestions"):
    if requirement_input:
        with st.spinner("Generating product suggestions..."):
            try:
                model = genai.GenerativeModel("gemini-2.0-flash")
                prompt = f"{SYSTEM_PROMPT}\n\nRequirement:\n{requirement_input}"
                response = model.generate_content(prompt)
                raw_output = response.text.strip()

                if not raw_output:
                    st.error("Error: The model returned an empty response. Please try again.")
                else:
                    # Display the model output as plain text instead of parsing JSON
                    st.success("Generated Output:")
                    st.code(raw_output, language="text")
            except Exception as e:
                st.error(f"An unexpected error occurred: {e}")
                st.code(raw_output if 'raw_output' in locals() else "No raw output available.", language="text")
    else:
        st.warning("Please enter a software requirement.")
