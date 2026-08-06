import csv
from flask import Flask, jsonify, render_template, request, session
import stripe
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from data_handle import get_latest_data, append_data_row
app = Flask(__name__)
app.secret_key = 'super_secret_key'

# Initialize SQLite Database on startup
def init_db():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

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
def register():
    if session.get('logged_in'):
         return render_template("index.html")
    return render_template('registration.html')

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Missing username or password"}), 400

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT password_hash FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    conn.close()

    if user and check_password_hash(user[0], password):
        session['logged_in'] = True
        session['username'] = username
        return jsonify({"message": "Login successful", "user": username}), 200
    else:
        return jsonify({"error": "Invalid username or password"}), 401


@app.route('/api/register', methods=['POST'])
def api_register():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Missing username or password"}), 400

    hashed_password = generate_password_hash(password)

    try:
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', (username, hashed_password))
        conn.commit()
        conn.close()
    except sqlite3.IntegrityError:
        return jsonify({"error": "Username already taken"}), 400

    session['logged_in'] = True
    session['username'] = username
    return jsonify({"message": "Registration successful", "user": username}), 200

@app.route('/api/logout', methods=['POST'])
def api_logout():
    session.clear()
    return jsonify({"message": "Logout successful"}), 200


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



stripe.api_key = "sk_test_51U1NPQAFFz7AYLEUcbyOEsRAmX7H2CwoUF5HDzy6eGxk5aZ1HZkiEzTsiu5RdlzMG0iiMNj3x5D9YnCC8A9efSqG00dnjoDgi0"
# Get this signing secret from your Stripe Dashboard under Developers > Webhooks
ENDPOINT_SECRET = "whsec_3687b470bdf3072bd611f3e63625a3c263cc9faef7c99b603cb4995551d43b18"


@app.route('/webhook', methods=['POST'])
def stripe_webhook():
    payload = request.data
    sig_header = request.headers.get('Stripe-Signature')
    event = None

    try:
        # Verify the event came securely from Stripe
        event = stripe.Webhook.construct_event(
            payload, sig_header, ENDPOINT_SECRET
        )
    except ValueError:
        return jsonify({'error': 'Invalid payload'}), 400
    except stripe.error.SignatureVerificationError:
        return jsonify({'error': 'Invalid signature'}), 400

    # Listen for the checkout completion event
    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']

        # Extract customer info
        customer_email = session.get('customer_details', {}).get('email')

        # TODO: Update your database here to set user status to paid = True
        print(f"Payment verified for: {customer_email}")

    return jsonify({'status': 'success'}), 200


if __name__ == "__main__":
  init_db()
  app.run(debug=True)