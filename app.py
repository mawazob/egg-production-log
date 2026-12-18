from flask import Flask, jsonify, request, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

records = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/eggs", methods=["POST"])
def add_record():
    data = request.get_json()

    if not data or "shed" not in data or "date" not in data or "count" not in data:
        return jsonify({"error": "shed, date and count are required"}), 400

    if not isinstance(data["count"], int) or data["count"] < 0:
        return jsonify({"error": "count must be a whole number, 0 or more"}), 400

    record = {
        "id": len(records) + 1,
        "shed": data["shed"],
        "date": data["date"],
        "count": data["count"]
    }
    records.append(record)
    return jsonify(record), 201

@app.route("/api/eggs", methods=["GET"])
def get_records():
    total = 0
    result = []

    for r in records:
        total = total + r["count"]
        result.append({
            "id": r["id"],
            "shed": r["shed"],
            "date": r["date"],
            "count": r["count"],
            "running_total": total
        })

    return jsonify({"records": result, "total": total})

if __name__ == "__main__":
    app.run(debug=True)