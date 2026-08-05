from flask import Flask, render_template, jsonify
import os

app = Flask(__name__)


@app.route('/')
def home():
    # Renders the HTML file in the templates/ folder
    return render_template('index.html')


@app.route('/api/data')
def get_data():
    file_path = os.path.join(app.root_path, 'data', 'benchmark_info.txt')

    # Read text file content safely
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text_content = f.read()
    except FileNotFoundError:
        text_content = "Benchmark text file not found."

    # Send text and benchmark metrics as JSON
    return jsonify({
        "info": text_content,
        "crude_oil_price": 78.50,
        "gold_price": 2400.00
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)