import csv
import os
from flask import Flask, jsonify, render_template, request, session

app = Flask(__name__)
app.secret_key = 'backend_secret_key_here'

# Mock database
USER_CREDENTIALS = {
    "admin": "password123"
}

# --- DISK READS AT STARTUP (Run only once when app loads) ---

def load_price_data():
    data = []
    file_path = os.path.join(app.root_path, 'fintech_data.csv')
    try:
        with open(file_path, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                cleaned_row = {k.strip(): v for k, v in row.items() if k is not None}

                # Extract the year from the Timestamp string (e.g., "2026-01-01 00:00:00" -> 2026)
                timestamp = cleaned_row.get("Timestamp", "")
                year = int(timestamp.split("-")[0]) if timestamp else 2026

                data.append({
                    "year": year,
                    "oil": float(cleaned_row.get("Crude_Oil_WTI_USD", 0.0)),
                    "groceries": float(cleaned_row.get("Local_Gas_USD_Gallon", 0.0)),
                })
    except Exception as e:
        print(f"Error reading fintech_data.csv: {e}")
        # Fallback data if file structure is empty or missing
        data = [
            {"year": 2026, "oil": 75.0, "groceries": 3.09},
        ]
    return data

def load_benchmark_info():
    file_path = os.path.join(app.root_path, 'data', 'benchmark_info.txt')
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return "Benchmark text file not found."

# Load files into memory on server start
PRICE_DATA = load_price_data()
BENCHMARK_INFO = load_benchmark_info()


# --- ROUTES ---

@app.route("/")
def index():
    return render_template("index.html")


@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')


@app.route("/api/game-data", methods=['GET'])
def get_game_data():
    # Pulls directly from memory (PRICE_DATA)
    current_round = PRICE_DATA[0] if PRICE_DATA else {"year": 1973, "oil": 3.89, "groceries": 45.20}

    return jsonify({
        "username": "StudentPro",
        "level": 10,
        "streak": 1,
        "unlocked_progress": 45,
        "info": (
            "Global benchmark rates like Crude Oil dictate transport costs,"
            " directly inflating your weekly grocery bills over decades."
        ),
        "game": {
            "year": current_round["year"],
            "oil_price": current_round["oil"],
            "grocery_price": current_round["groceries"],
            "correct": "higher" if current_round["groceries"] > current_round["oil"] else "lower",
        },
        "chart_history": PRICE_DATA,
    })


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


@app.route('/api/logout', methods=['POST'])
def api_logout():
    session.clear()
    return jsonify({"message": "Logout successful"}), 200


@app.route('/api/data', methods=['GET'])
def get_data():
    if not session.get('logged_in'):
        return jsonify({"error": "Unauthorized. Please log in first."}), 401

    # Pulls directly from memory (BENCHMARK_INFO)
    return jsonify({
        "info": BENCHMARK_INFO,
        "crude_oil_price": 78.50,
        "gold_price": 2400.00
    })


if __name__ == "__main__":
    app.run(debug=True)