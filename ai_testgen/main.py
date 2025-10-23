import os
import json
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load system prompt
with open("prompts/testcase_prompt.txt", "r") as f:
    SYSTEM_PROMPT = f.read()

app = FastAPI()

class RequirementInput(BaseModel):
    requirement: str

@app.post("/generate_testcases")
def generate_testcases(input: RequirementInput):
    model = genai.GenerativeModel("gemini-2.0-flash")
    prompt = f"{SYSTEM_PROMPT}\n\nRequirement:\n{input.requirement}"
    response = model.generate_content(prompt)
    raw_output = response.text.strip()
    try:
        return json.loads(raw_output)
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=500, detail="Model output was not valid JSON:\n" + raw_output)