from flask import Flask, jsonify, render_template, request
from data_handle import get_latest_data, append_data_row

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


# GET Route: Fetch data from the CSV file
@app.route('/api/data', methods=['GET'])
def fetch_data():
    data, status_code = get_latest_data()
    return jsonify(data), status_code


# POST Route: Append new data to the CSV file
@app.route('/api/data', methods=['POST'])
def add_data():
    req_data = request.get_json() or {}

    new_row = [
        req_data.get("timestamp", ""),
        req_data.get("crude_oil_price", ""),
        req_data.get("gold_price", ""),
        req_data.get("extra_metric", "0.00")
    ]

    result, status_code = append_data_row(new_row)
    return jsonify(result), status_code


if __name__ == '__main__':
    app.run(debug=True)