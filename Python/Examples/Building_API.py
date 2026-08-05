#Installation: pip install fastapi uvicorn requests pydantic

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests

app = FastAPI(title="Item Store API")

#Mock database
items_db = {
    1: {"name": "Laptop", "price": 999.99},
    2: {"name": "Mouse", "price": 25.50}
}

class ItemSchema(BaseModel):
    name: str
    price: float

@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Item not found")
    return items_db[item_id]

@app.post("/items/", status_code=201)
def create_item(item: ItemSchema):
    new_id = max(items_db.keys(), default=0) + 1
    items_db[new_id] = item.model_dump()
    return {"id": new_id, **items_db[new_id]}


def fetch_public_todo():
    url = "https://jsonplaceholder.typicode.com/todos/1"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()  # Raises HTTPError for bad responses (4xx/5xx)
        data = response.json()
        print(f"Fetched Todo: {data['title']} (Completed: {data['completed']})")
    except requests.exceptions.RequestException as e:
        print(f"API Request Failed: {e}")

if __name__ == "__main__":
    fetch_public_todo()