# Date Analyzer REST API (Python + Flask)

This is a simple Python-based RESTful web service that accepts a JSON payload with a date and returns a message indicating whether the day is "good", "bad", or "neutral" based on the provided date.

## Features

- **Endpoint:** `POST /analyze-date`
- **Input:** JSON object with a `date` field (string, format `YYYY-MM-DD`)
- **Output:** JSON object with a `message` field containing `"good"`, `"bad"`, or `"neutral"`
- **Input validation** and **error handling**
- **Comprehensive docstrings** and code readability
- **Instructions for running locally**

---

## Getting Started

### 1. Clone the Repository

```sh
git clone https://github.com/yourusername/date-analyzer.git
cd date-analyzer
```

### 2. Create a Virtual Environment (optional but recommended)

```sh
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```sh
pip install flask
```

### 4. Run the Service

```sh
python app.py
```
The service will start on [http://localhost:5000](http://localhost:5000).

---

## Usage

### API Endpoint

```
POST /analyze-date
```

#### Request Body

```json
{
  "date": "YYYY-MM-DD"
}
```

#### Example

```sh
curl -X POST -H "Content-Type: application/json" \
     -d '{"date":"2025-11-06"}' \
     http://localhost:5000/analyze-date
```

##### Example Response

```json
{"message": "bad"}
```

---

## Error Handling

- Invalid content-type or malformed JSON:
  - `{"error": "Missing or invalid JSON in request."}`
- Missing or invalid `date` field:
  - `{"error": "Missing or invalid 'date' field. Expected ISO 8601 date string."}`
- Incorrect date format:
  - `{"error": "Invalid date format. Please use YYYY-MM-DD."}`

---

## How does it decide "good", "bad", or "neutral"?

- If the given day of the month is odd: `"good"`
- If the day is even and divisible by 6: `"bad"`
- Otherwise: `"neutral"`

Feel free to update the logic in `analyze_date()` per your needs.

---

## License

[MIT](LICENSE)
