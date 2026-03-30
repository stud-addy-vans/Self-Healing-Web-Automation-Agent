from fastapi import FastAPI, Query
from agent.controller import AgentController

app = FastAPI()

agent = AgentController()


@app.get("/")
def home():
    return {"message": "Self-Healing Web Automation Agent Running"}


@app.get("/extract")
def extract(
    url: str = Query(...),
    instruction: str = Query(...)
):
    return agent.run(url, instruction)