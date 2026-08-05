#GET (read)

from flask import app


@app.route('/users')
def get_users():
    return jsonify(users)

#POST (Create)

@app.route('/users', methods=['POST'])
def add_user():
    db.save(request.json)

#PUT (update)

@app.route('/users/<int:id>', methods=['PUT'])
def update_user(id):
    db.replace(id, request.json)

#DELETE (delete)

@app.route('/users/<int:id>', methods=['DELETE'])
def delete_user(id):
    db.delete(id)