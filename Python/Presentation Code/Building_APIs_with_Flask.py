# Install: pip install flask

from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/api/v1/resources', methods=['GET'])
def get_data():
    data = {
        "Status": "Success",
        "Message": "Hello API!"
    }
    return jsonify(data), 200

if __name__ == '__main__':
    app.run(debug=True)