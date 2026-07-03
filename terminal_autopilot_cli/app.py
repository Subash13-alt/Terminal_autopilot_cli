from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

from core.workflow_manager import run_workflow
from agents.memory_agent import save_task

app = FastAPI(
    title="Terminal AutoPilot Pro",
    description="Agentic AI Workflow System",
    version="1.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request Model
class TaskRequest(BaseModel):
    task: str


# Frontend Route
@app.get("/")
def home():
    return FileResponse("frontend/autopilot_v3.html")


# Health Route
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# Debug Route
@app.get("/debug")
def debug():
    return {
        "message": "Backend Running Successfully"
    }


# Main Agent Workflow
@app.post("/execute-task")
def execute_task(req: TaskRequest):

    print("\n==============================")
    print("API HIT")
    print("Task Received:", req.task)
    print("==============================\n")

    try:

        result = run_workflow(req.task)

        print("\nWORKFLOW RESULT:")
        print(result)

        save_task(
            req.task,
            result.get("success", False)
        )

        return {
            "status": "success",
            "data": result
        }

    except Exception as e:

        print("\nERROR OCCURRED:")
        print(str(e))

        return {
            "status": "error",
            "message": str(e)
        }