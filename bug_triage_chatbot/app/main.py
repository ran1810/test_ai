from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from app.triage import classify_severity, recommend_team

app = FastAPI()

app.mount("/static", StaticFiles(directory="app/static"), name="static")

templates = Jinja2Templates(directory="app/static")

class BugInput(BaseModel):
    message: str

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/chat")
def chat_response(bug: BugInput):
    severity = classify_severity(bug.message)
    team = recommend_team(bug.message)
    return {
        "response": f"This bug appears to be **{severity}** severity. I recommend assigning it to the **{team}**."
    }
