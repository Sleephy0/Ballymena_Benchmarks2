import csv
import random
from flask import Flask, jsonify, render_template

app = Flask(__name__)


def load_price_data():
  data = []
  try:
    with open("data/fintech_data.csv", mode="r", encoding="utf-8") as f:
      reader = csv.DictReader(f)
      for row in reader:
        data.append({
            "year": int(row["year"]),
            "oil": float(row["oil"]),
            "groceries": float(row["groceries"]),
        })
  except Exception as e:
    print(f"Notice: Using default fallback data ({e})")
    data = [
        {"year": 1973, "oil": 3.89, "groceries": 45.20},
        {"year": 1980, "oil": 37.42, "groceries": 65.50},
        {"year": 1990, "oil": 24.50, "groceries": 88.00},
        {"year": 2000, "oil": 27.38, "groceries": 110.40},
        {"year": 2008, "oil": 99.75, "groceries": 150.20},
        {"year": 2020, "oil": 39.61, "groceries": 185.00},
    ]
  return data


@app.route("/")
def index():
  return render_template("index.html")

@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')
@app.route("/api/data")
def get_data():
  history = load_price_data()
  current_round = (
      random.choice(history)
      if history
      else {"year": 1973, "oil": 3.89, "groceries": 45.20}
  )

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
          "correct": (
              "higher"
              if current_round["groceries"] > current_round["oil"]
              else "lower"
          ),
      },
      "chart_history": history,
  })


if __name__ == "__main__":
  app.run(debug=True)


  @app.route('/register', methods=['GET'])
  def register():
      return render_template('registration.html')


  @app.route('/api/register', methods=['POST'])
  def api_register():
      # Insert database or data storage saving logic here
      return jsonify({"status": "success"}), 200