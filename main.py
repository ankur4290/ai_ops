from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from pydantic import BaseModel

from agents.planner_agent import create_plan
from agents.executor_agent import execute_plan
from agents.verifier_agent import verify_result

app = FastAPI()

class TaskRequest(BaseModel):
    task: str

@app.post("/run")
def run_task(request: TaskRequest):
    plan = create_plan(request.task)
    result = execute_plan(plan, request.task)

    if not verify_result(request.task, result):
        return {
            "status": "incomplete",
            "plan": plan,
            "result": result
        }

    return {
        "status": "success",
        "plan": plan,
        "result": result
    }
