import csv
from flask import Flask, jsonify, render_template, request,session
from data_handle import get_latest_data, append_data_row

app = Flask(__name__)



USER_CREDENTIALS = {
   "username": "username",
   "password": "password"
}
def load_price_data():
  data = []
  try:
    with open("fintech_data.csv", mode="r", encoding="utf-8") as f:
      reader = csv.DictReader(f)
      for row in reader:
        data.append({
            "year": int(row["year"]),
            "oil": float(row["oil"]),
            "groceries": float(row["groceries"]),
        })
  except Exception as e:
    print(f"Error reading fintech_data.csv: {e}")
    # Fallback data if file structure is empty or missing
    data = [
        {"year": 1973, "oil": 3.89, "groceries": 45.20},
        {"year": 1980, "oil": 37.42, "groceries": 65.50},
        {"year": 1990, "oil": 24.50, "groceries": 88.00},
    ]
  return data


@app.route("/")
def index():
  return render_template("index.html")

@app.route('/login', methods=['GET'])
def login():
    
    return render_template('login.html')
@app.route('/register', methods=['GET'])
def login():
    
    return render_template('registration.html')
@app.route('/api/data', methods=['GET'])
def fetch_data():
    data, status_code = get_latest_data()
    return jsonify(data), status_code

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Missing username or password"}), 400

    if username in USER_CREDENTIALS and USER_CREDENTIALS[username] == password:
        session['logged_in'] = True
        session['username'] = username
        return jsonify({"message": "Login successful", "user": username}), 200
    else:
        return jsonify({"error": "Invalid username or password"}), 401
@app

@app.route('/api/logout', methods=['POST'])
def api_logout():
    session.clear()
    return jsonify({"message": "Logout successful"}), 200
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




if __name__ == "__main__":
  app.run(debug=True)