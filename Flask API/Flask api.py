import csv
import os
from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Dynamically construct the path to 'data/fintech_data.csv' relative to the project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH = os.path.join(BASE_DIR, "data", "fintech_data.csv")


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/api/data', methods=['GET'])
def get_data():
    try:
        # --- READING THE CSV (using csv.reader) ---
        with open(FILE_PATH, mode="r", encoding="utf-8") as file:
            reader = csv.reader(file)
            all_rows = list(reader)

        if not all_rows or len(all_rows) < 2:
            return jsonify({"error": "CSV file contains no data rows"}), 400

        # Grab the latest update (the last row in the list)
        latest_row = all_rows[-1]

        # Index mapping based on your sample new_row structure:
        # latest_row[0] -> Timestamp       (e.g., "2026-08-05 15:00:00")
        # latest_row[1] -> Crude Oil WTI   (e.g., "76.50")
        # latest_row[2] -> Gold USD        (e.g., "2010.00")
        response_data = {
            "info": f"Market context updated as of {latest_row[0]}.",
            "crude_oil_price": latest_row[1],
            "gold_price": latest_row[2]
        }

        return jsonify(response_data)

    except FileNotFoundError:
        return jsonify({"error": f"CSV file not found at: {FILE_PATH}"}), 404
    except IndexError:
        return jsonify({"error": "CSV row data does not have expected number of columns"}), 500
    except Exception as e:
        return jsonify({"error": f"An unexpected error occurred: {str(e)}"}), 500


if __name__ == '__main__':
    app.run(debug=True)