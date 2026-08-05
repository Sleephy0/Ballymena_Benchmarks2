from flask import Flask, jsonify, render_template
import csv

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/api/data', methods=['GET'])
def get_data():
    try:
        with open('fintech_data.csv', mode='r', encoding='utf-8') as file:
            csv_reader = csv.DictReader(file)

            # Read all rows into a list to easily target the final row
            all_rows = list(csv_reader)

            if not all_rows:
                return jsonify({"error": "CSV file is empty"}), 400

            # Grab the latest update (the last row in the CSV)
            latest_row = all_rows[-1]

            # Map the CSV columns to match your exact JavaScript property names
            response_data = {
                "info": f"Market context updated as of {latest_row['Timestamp']}.",
                "crude_oil_price": latest_row['Crude_Oil_WTI_USD'],
                "gold_price": latest_row['Gold_USD_Oz']
            }

            return jsonify(response_data)

    except FileNotFoundError:
        return jsonify({"error": "CSV file not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)
