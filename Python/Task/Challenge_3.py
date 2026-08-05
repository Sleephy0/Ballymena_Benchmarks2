"""
CAPSTONE CHALLENGE 3: Task Management API + CSV Reporting
Skills Tested: FastAPI, Pandas, File I/O, Error Handling

Tasks:
1. Build a FastAPI app with two endpoints:
   - POST `/logs`: Receives JSON log payloads `{"user": str, "action": str, "status_code": int}` 
     and stores them in an in-memory list.
   - GET `/export`: Reads the in-memory log list into a Pandas DataFrame and exports it to `audit_logs.csv`.
2. Ensure invalid status codes (< 100 or > 599) raise a FastAPI 400 HTTPException.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd

app = FastAPI()