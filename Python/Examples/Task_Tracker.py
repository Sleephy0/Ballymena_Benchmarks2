import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

tasks_db = {}
task_id_counter = 1

class TaskCreate(BaseModel):
    title: str
    completed: bool = False

@app.get("/tasks")
def get_all_tasks():
    return {"tasks": tasks_db}

@app.post("/tasks", status_code=201)
def add_task(task: TaskCreate):
    global task_id_counter
    new_task = {"id": task_id_counter, **task.model_dump()}
    tasks_db[task_id_counter] = new_task
    task_id_counter += 1
    return new_task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id not in tasks_db:
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found.")
    deleted = tasks_db.pop(task_id)
    return {"message": "Task deleted successfully", "deleted": deleted}