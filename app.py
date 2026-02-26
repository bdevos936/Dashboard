from flask import Flask, request, jsonify

app = Flask(__name__)

SUMMARY_DATA = {
    "totalStaff": 150,
    "totalSales": 120000,
    "salesThisMonth": 20
}

PEOPLE = [
    {"firstName": "Alex", "lastName": "Peters"},
    {"firstName": "Alexis", "lastName": "Rhine"},
    {"firstName": "Allen", "lastName": "Stone"},
    {"firstName": "Beth", "lastName": "Johnson"}
]

@app.route("/dashboard", methods=["GET"])
def view_dashboard():
    return jsonify(SUMMARY_DATA), 200


@app.route("/search", methods=["GET"])
def search_dashboard():
    term = request.args.get("search", "").strip()

    if term == "":
        return jsonify({"Search": "", "Results": []}), 200

    t = term.lower()
    results = [
        p for p in PEOPLE
        if t in p["firstName"].lower()
        or t in p["lastName"].lower()
    ]

    return jsonify({"Search": term, "Results": results}), 200


@app.route("/refresh", methods=["GET"])
def refresh_dashboard():
    refreshed = {
        "totalStaff": 152,
        "totalSales": 121500,
        "salesThisMonth": 22
    }
    return jsonify(refreshed), 200


if __name__ == "__main__":
    app.run(port=8000, debug=True)