from flask import Flask, abort, jsonify

app = Flask(__name__)

@app.errorhandler(404)
def get_resources(id):
    res = db.get(id)
    if not res:
        return jsonify({'error': 'Not found'}), 404
    if not res.has_permission(request.user):
        abort(403)