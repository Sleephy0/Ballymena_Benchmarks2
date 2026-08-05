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
import uvicorn as uvicorn

app = FastAPI()
tasks_db = {}
task_id_counter = 1

@app.route("/tasks", methods=['GET'])
def tasks():
    from flask import Flask, jsonify

    @app.route('/', methods=['POST'])
    def home():
        return jsonify({'data': 'hello world'})

    @app.route('/home/<int:num>', methods=[''])
    def disp(num):
        return jsonify({'data': num ** 2})

    if __name__ == '__main__':
        uvicorn.run(app, host='0.0.0.0', port=8000)
