
"""
CHALLENGE 1: Task Tracker API (FastAPI)
Create a small FastAPI application with the following endpoints:
1. GET `/tasks`: Returns all tasks in a dictionary.
2. POST `/tasks`: Accepts a JSON body with `title` (str) and `completed` (bool, default False).
   Adds it to the tasks dictionary with an auto-incremented ID and returns status 201.
3. DELETE `/tasks/{task_id}`: Deletes the task by ID. If not found, raises 404 HTTP Exception.
"""
from fastapi import FastAPI, HTTPException
import flask as flk
from pydantic import BaseModel
import uvicorn as uvicorn

app = FastAPI()
tasks_db = {"Test"}
task_id_counter = 1

# Pydantic model for input validation - Added code
class TaskCreate(BaseModel):
    title: str
    completed: bool = False

@app.get("/")
def tasks():
    #from flask import Flask, jsonify
    return tasks_db

@app.post("/", status_code=201)
def create_task(task: TaskCreate):
    global task_id_counter

    new_task = {
        "id": task_id_counter,
        "title": task.title,
        "completed": task.completed,
    }

    tasks_db[task_id_counter] = new_task
    task_id_counter += 1

    return new_task

#@app.route('/home/<int:num>', methods=[''])
#def disp(num):
#    return jsonify({'data': num ** 2})

if __name__ == '__main__':
     uvicorn.run(app, host='127.0.0.1', port=8000)