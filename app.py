import csv
import os
from pathlib import Path
from flask import Flask, request, jsonify

app = Flask(__name__)
API_KEY = os.environ.get("API_KEY")
CSV_FILE = Path(__file__).parent / "data.csv"   


@app.route('/')
def home():
    return jsonify({
        "message": "Welcome to Number Info API",
        "usage": "/info?number=PHONE_NUMBER&key=YOUR_KEY"
    })


@app.route('/info', methods=['GET'])
def number_info():
    if not API_KEY or request.args.get('key') != API_KEY:
        return jsonify({"error": "Wrong API key"}), 401

    phone_number = request.args.get('number')
    if not phone_number:
        return jsonify({"error": "Please provide ?number= parameter"}), 400
    if not phone_number.isdigit():
        return jsonify({"error": "Invalid phone number format"}), 400

    try:
        with CSV_FILE.open(newline="", encoding="utf-8-sig") as file:
            for row in csv.DictReader(file):
                if row["MOBILE"] == phone_number:
                    data = {
                        "Number": phone_number,
                        "Owner Name": row["CUSTOMERNAME"],
                        "Owner Address": row["ADDRESS"],
                        "City": row["CITY"],
                        "State": row["STATEDESC"],
                        "All Details": row,   
                    }
                    return jsonify(data)
        return jsonify({"error": "No data found for this number."}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
