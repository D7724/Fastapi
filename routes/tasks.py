from fastapi import APIRouter

router = APIRouter(prefix="/tasks")

@router.get("/")
def get_tasks():
    return [{"id": 1, "title": "Example task"}]

@router.post("/")
def create_task(task: dict):
    return {"message": "Task created", "task": task}