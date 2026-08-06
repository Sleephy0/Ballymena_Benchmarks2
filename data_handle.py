import csv
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "data", "fintech_data.csv")


def get_latest_data():
    """Reads the CSV file and returns data structured for the frontend game dashboard."""
    try:
        with open(FILE_PATH, mode="r", encoding="utf-8") as file:
            reader = csv.reader(file)
            all_rows = list(reader)

        if not all_rows or len(all_rows) < 2:
            return {"error": "CSV file contains no data rows"}, 400

        # Grab the header and latest row
        header = all_rows[0]
        latest_row = all_rows[-1]

        # Build recent history for the Chart.js graph (last 5 rows or all available)
        chart_history = []
        for row in all_rows[1:]:  # Skip header
            chart_history.append({
                "year": row[0],
                "oil": float(row[1]),
                "groceries": float(row[2]) if len(row) > 2 else 0.0
            })

        # Construct the exact JSON payload your JS code is waiting for
        response_data = {
            "username": "Trader",
            "level": 2,
            "streak": 4,
            "info": f"Market context updated as of {latest_row[0]}.",
            "game": {
                "year": latest_row[0],
                "oil_price": float(latest_row[1]),
                "grocery_price": float(latest_row[2]) if len(latest_row) > 2 else 0.0,
                "correct": "higher"  # Adjust based on your game rule logic
            },
            "unlocked_progress": 65,
            "chart_history": chart_history
        }

        return response_data, 200

    except FileNotFoundError:
        return {"error": f"CSV file not found at: {FILE_PATH}"}, 404
    except Exception as e:
        return {"error": f"An unexpected error occurred: {str(e)}"}, 500


def append_data_row(new_row):
    """Appends a new list of values as a row at the end of the CSV file."""
    try:
        with open(FILE_PATH, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(new_row)
        return {"message": "Data successfully recorded"}, 201

    except FileNotFoundError:
        return {"error": f"CSV file not found at: {FILE_PATH}"}, 404
    except Exception as e:
        return {"error": f"Failed to write to CSV: {str(e)}"}, 500