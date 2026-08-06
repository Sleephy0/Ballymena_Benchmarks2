from flask import Flask, jsonify, render_template

app = Flask(__name__)


def load_price_data():
  data = []
  try:
    with open("prices.txt", "r") as f:
      for line in f:
        parts = line.strip().split(",")
        if len(parts) == 3:
          data.append({
              "year": int(parts[0].strip()),
              "oil": float(parts[1].strip()),
              "groceries": float(parts[2].strip()),
          })
  except FileNotFoundError:
    # Fallback default data if prices.txt isn't created yet
    data = [
        {"year": 1973, "oil": 3.89, "groceries": 45.20},
        {"year": 1980, "oil": 37.42, "groceries": 65.50},
        {"year": 1990, "oil": 24.50, "groceries": 88.00},
        {"year": 2008, "oil": 99.75, "groceries": 150.20},
    ]
  return data


@app.route("/")
def index():
  return render_template("index.html")


@app.route("/api/data")
def get_data():
  history = load_price_data()
  # Pick the first entry for the active game round
  current_round = history[0]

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
      "chart_history": history,  # Sent to frontend for the graph
  })


if __name__ == "__main__":
  app.run(debug=True)