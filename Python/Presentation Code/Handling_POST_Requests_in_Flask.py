# Process incoming Json data via POST

from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/api/v1/users', methods=['POST'])
def create_user():
    data = request.get_json()

    if not data or 'username' not in data:
        return jsonify({"error": "Bad Request"}), 400

    # Process database insertion here...
    response = {
        "Status": "created",
        "Message": data['username']
    }
    return jsonify(response), 201