import csv
import sqlite3
from flask import Flask, jsonify, render_template, request, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
import random
import stripe
from data_handle import get_latest_data, append_data_row

app = Flask(__name__)
app.secret_key = 'super_secret_key'


# 1. Initialize SQLite Database with the 'paid' column
def init_db():
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''
                   CREATE TABLE IF NOT EXISTS users
                   (
                       id
                       INTEGER
                       PRIMARY
                       KEY
                       AUTOINCREMENT,
                       username
                       TEXT
                       UNIQUE
                       NOT
                       NULL,
                       password_hash
                       TEXT
                       NOT
                       NULL,
                       paid
                       INTEGER
                       NOT
                       NULL
                       DEFAULT
                       0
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
                    "timestamp": row.get("Timestamp", "1973"),
                    "oil": float(row.get("Crude_Oil_WTI_USD", 3.89)),
                    "gold": float(row.get("Gold_USD_Oz", 100.00)),
                    "gas": float(row.get("Local_Gas_USD_Gallon", 0.50)),
                    "groceries": float(row.get("Grocery_Basket_USD", 45.20)),
                })
    except Exception as e:
        print(f"Error reading fintech_data.csv: {e}")
        data = [
            {"timestamp": "1973", "oil": 3.89, "gold": 97.00, "gas": 0.39, "groceries": 45.20},
            {"timestamp": "1980", "oil": 37.42, "gold": 612.00, "gas": 1.22, "groceries": 65.50},
        ]
    return data


# 2. Protected Main Route (Checks Payment Status)
@app.route("/")
def index():
    # If user is not logged in at all, send them to login
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    username = session.get('username')

    # Check database to see if this user has paid
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT paid FROM users WHERE username = ?', (username,))
    user_record = cursor.fetchone()
    conn.close()

    # If user record doesn't exist or paid is not 1, redirect to pricing page
    if not user_record or user_record[0] != 1:
        return redirect(url_for('pricing'))

    # Otherwise, they have paid—let them view the main page
    return render_template("index.html")


@app.route("/pricing")
def pricing():
    return render_template("pricing.html")


@app.route('/login', methods=['GET'])
def login():
    # If the user is already logged in, send them to the home page
    if session.get('logged_in'):
        return redirect(url_for('index'))
    
    return render_template('login.html')


@app.route('/register', methods=['GET'])
def register():
    # If the user is already logged in, send them to the home page
    if session.get('logged_in'):
        return redirect(url_for('index'))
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
        # Insert new user with default paid = 0
        cursor.execute('INSERT INTO users (username, password_hash, paid) VALUES (?, ?, ?)',
                       (username, hashed_password, 0))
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


@app.route('/api/data', methods=['GET'])
def get_data():
    all_rows = load_price_data()
    game_round = random.choice(all_rows) if all_rows else {"timestamp": "1973", "oil": 3.89, "gold": 97.0, "gas": 0.39,
                                                           "groceries": 45.20}

    clash_type = random.choice([0, 1, 2])
    if clash_type == 0:
        item_a_name, val_a, unit_a = "Crude Oil", game_round["oil"], "per Barrel"
        item_b_name, val_b, unit_b = "Groceries", game_round["groceries"], "Average Weekly"
        correct_dir = "higher" if val_b > val_a else "lower"
    elif clash_type == 1:
        item_a_name, val_a, unit_a = "Gold", game_round["gold"], "per Oz"
        item_b_name, val_b, unit_b = "Groceries", game_round["groceries"], "Average Weekly"
        correct_dir = "higher" if val_b > val_a else "lower"
    else:
        item_a_name, val_a, unit_a = "Crude Oil", game_round["oil"], "per Barrel"
        item_b_name, val_b, unit_b = "Gold", game_round["gold"], "per Oz"
        correct_dir = "higher" if val_b > val_a else "lower"

    response_payload = {
        "username": session.get('username', 'StudentPro'),
        "level": 10,
        "streak": 3,
        "unlocked_progress": 45,
        "lesson": "Analyzing multi-decade macroeconomic columns demonstrates how raw commodities influence consumer brackets.",
        "game": {
            "year": game_round["timestamp"],
            "item_a_name": item_a_name, "item_a_val": val_a, "unit_a": unit_a,
            "item_b_name": item_b_name, "item_b_val": val_b, "unit_b": unit_b,
            "correct": correct_dir
        },
        "chart_history": all_rows
    }
    return jsonify(response_payload), 200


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
# copy this -> stripe listen --forward-to localhost:5000/webhook

ENDPOINT_SECRET = "whsec_3687b470bdf3072bd611f3e63625a3c263cc9faef7c99b603cb4995551d43b18"


@app.route('/webhook', methods=['POST'])
def stripe_webhook():
    payload = request.data
    sig_header = request.headers.get('Stripe-Signature')
    event = None

    try:
        event = stripe.Webhook.construct_event(payload, sig_header, ENDPOINT_SECRET)
    except ValueError:
        return jsonify({'error': 'Invalid payload'}), 400
    except stripe.error.SignatureVerificationError:
        return jsonify({'error': 'Invalid signature'}), 400

    if event['type'] == 'checkout.session.completed':
        session_obj = event['data']['object']

        # Safely extract customer email using Stripe object attributes
        customer_email = None

        details = getattr(session_obj, 'customer_details', None)
        if details:
            customer_email = getattr(details, 'email', None)

        if not customer_email:
            customer_email = getattr(session_obj, 'customer_email', None)

        if customer_email:
            conn = sqlite3.connect('users.db')
            cursor = conn.cursor()

            # 1. Update user where username matches the customer email
            cursor.execute('UPDATE users SET paid = 1 WHERE username = ?', (customer_email,))

            # 2. Safety fallback: If no row matched by email, fallback to marking the most recent unpaid user as paid
            # (useful if testing locally with arbitrary stripe checkout emails that don't match your exact database registration names)
            if cursor.rowcount == 0:
                cursor.execute(
                    'UPDATE users SET paid = 1 WHERE id = (SELECT id FROM users WHERE paid = 0 ORDER BY id DESC LIMIT 1)')
                print(f"No direct username match for '{customer_email}'. Marked latest unpaid user as paid instead.")

            conn.commit()
            conn.close()
            print(f"Payment verified for: {customer_email}")
        else:
            print("Webhook received, but no customer email found on session.")

    return jsonify({'status': 'success'}), 200
# 3. Updated Bypass Route (Marks Paid and Redirects to Main Page)
@app.route('/bypass-payment', methods=['GET'])
def bypass_payment():
    if 'username' in session:
        username = session['username']

        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute('UPDATE users SET paid = 1 WHERE username = ?', (username,))
        conn.commit()
        conn.close()

        # Instantly redirect them to the main page since they are now marked as paid
        return redirect(url_for('index'))
    else:
        return redirect(url_for('login'))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)