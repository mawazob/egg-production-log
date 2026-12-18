from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
from datetime import datetime, timedelta

app = Flask(__name__)
CORS(app)

records = []
SHEDS = ["Shed A", "Shed B", "Shed C"]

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

    if data["shed"] not in SHEDS:
        return jsonify({"error": "shed must be Shed A, Shed B or Shed C"}), 400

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

@app.route("/api/eggs/summary", methods=["GET"])
def get_summary():
    by_shed = {}
    by_week = {}

    for r in records:
        shed = r["shed"]
        by_shed[shed] = by_shed.get(shed, 0) + r["count"]

        try:
            day = datetime.strptime(r["date"], "%Y-%m-%d")
        except (ValueError, TypeError):
            continue

        monday = day - timedelta(days=day.weekday())
        sunday = monday + timedelta(days=6)
        week = monday.strftime("%d/%m/%Y") + " to " + sunday.strftime("%d/%m/%Y")
        by_week[week] = by_week.get(week, 0) + r["count"]

    return jsonify({"by_shed": by_shed, "by_week": by_week})

if __name__ == "__main__":
    app.run(debug=True)