from fastapi import FastAPI
from fastapi import APIRouter
from auth import create_token
from routes.tasks import router as tasks_router

app = FastAPI()


# Grundaufbau einerFastApi-Anwendung
@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.post("/login")
def login():
    return {"access_token": create_token({"user_id": 1})}

app.include_router(tasks_router)