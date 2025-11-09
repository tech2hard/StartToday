from flask import Flask, request, jsonify
from datetime import datetime
from typing import Dict

app = Flask(__name__)

def analyze_date(date_str: str) -> str:
    """
    Analyze the provided date string and return one of: "good", "bad", or "neutral".

    Args:
        date_str (str): The input date string in ISO 8601 format (YYYY-MM-DD).

    Returns:
        str: Analysis result - "good", "bad", or "neutral".
    """
    try:
        # Parse the input date, strictly expecting YYYY-MM-DD format
        date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Invalid date format. Please use YYYY-MM-DD.")

    # Example date logic for illustration purposes:
    # - If day is odd -> "good"
    # - If day is even and divisible by 6 -> "bad"
    # - Otherwise -> "neutral"
    day = date_obj.day
    if day % 2 == 1:
        return "good"
    elif day % 6 == 0:
        return "bad"
    else:
        return "neutral"

@app.route('/analyze-date', methods=['POST'])
def analyze_date_endpoint():
    """
    POST endpoint to analyze a provided date.

    Expects JSON input: { "date": "YYYY-MM-DD" }
    Returns JSON: { "message": "good" | "bad" | "neutral" }
    """
    if not request.is_json:
        return jsonify({"error": "Missing or invalid JSON in request."}), 400

    data: Dict = request.get_json()
    date_str = data.get("date")

    if not isinstance(date_str, str):
        return jsonify({"error": "Missing or invalid 'date' field. Expected ISO 8601 date string."}), 400

    try:
        result = analyze_date(date_str)
    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400

    return jsonify({"message": result}), 200

@app.route('/', methods=['GET'])
def index():
    """
    Service index endpoint.
    """
    instructions = {
        "usage": "Send a POST request to /analyze-date with JSON: {\"date\": \"YYYY-MM-DD\"}",
        "example_curl": "curl -X POST -H \"Content-Type: application/json\" -d '{\"date\":\"2025-11-06\"}' http://localhost:5000/analyze-date"
    }
    return jsonify(instructions), 200

if __name__ == '__main__':
    app.run(debug=True)
