from pydantic import BaseModel, Field, EmailStr
from flask import Flask, request, jsonify

app = Flask(__name__)
class UserRequest(BaseModel):
    username: str = Field( min_length=3, max_length=50)
    email: EmailStr

class UserResponse(BaseModel):
    id: int
    username: str
    status: str = 'Active'

@app.route('/api/v2/users', methods=['POST'])

def create_user():
    payload = UserRequest.model_validate(request.json())
    res_data = UserResponse(id=101, username=payload.username)
    return jsonify(res_data.model_dump()), 201