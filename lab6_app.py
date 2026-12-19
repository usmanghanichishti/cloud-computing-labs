from flask import Flask, render_template_string
import requests
from collections import Counter

app = Flask(__name__)

LAT = 51.52369
LNG = -0.0395857
DATE = "2026-06"

@app.route("/")
def home():

    crime_url = (
        f"https://data.police.uk/api/crimes-street/all-crime"
        f"?lat={LAT}&lng={LNG}&date={DATE}"
    )

    category_url = (
        f"https://data.police.uk/api/crime-categories?date={DATE}"
    )

    crime_response = requests.get(crime_url, timeout=20)
    category_response = requests.get(category_url, timeout=20)

    if not crime_response.ok or not category_response.ok:
        return "Error fetching data from UK Police API", 502

    crimes = crime_response.json()
    categories = category_response.json()

    category_names = {
        item["url"]: item["name"]
        for item in categories
    }

    category_counts = Counter(
        crime["category"] for crime in crimes
    )

    outcome_counts = Counter()

    for crime in crimes:
        outcome = crime.get("outcome_status")

        if outcome is None:
            outcome_counts["No outcome recorded"] += 1
        else:
            outcome_counts[outcome.get("category", "Unknown")] += 1

    total_crimes = len(crimes)

    no_outcome = outcome_counts.get("No outcome recorded", 0)

    percentage = (
        (no_outcome / total_crimes) * 100
        if total_crimes else 0
    )

    html = """
    <html>
    <head>
        <title>UK Police Crime Dashboard</title>
        <style>
            body {
                font-family: Arial;
                margin: 35px;
                background: #f2f4f8;
            }
            h1, h2 {
                color: #17365d;
            }
            .card {
                background: white;
                padding: 20px;
                margin-bottom: 20px;
                border-radius: 8px;
            }
            table {
                width: 100%;
                border-collapse: collapse;
            }
            th, td {
                padding: 10px;
                text-align: left;
                border-bottom: 1px solid #ddd;
            }
            th {
                background: #e6edf5;
            }
        </style>
    </head>

    <body>
        <h1>UK Police Crime Dashboard</h1>

        <div class="card">
            <h2>Crime Summary</h2>
            <p><b>Total Crimes:</b> {{ total }}</p>
            <p><b>Location:</b> {{ lat }}, {{ lng }}</p>
            <p><b>Date:</b> {{ date }}</p>
            <p><b>No Outcome Percentage:</b> {{ percentage }}%</p>
        </div>

        <div class="card">
            <h2>Crime Categories</h2>
            <table>
                <tr><th>Category</th><th>Count</th></tr>
                {% for name, count in categories %}
                <tr><td>{{ name }}</td><td>{{ count }}</td></tr>
                {% endfor %}
            </table>
        </div>

        <div class="card">
            <h2>Crime Outcomes</h2>
            <table>
                <tr><th>Outcome</th><th>Count</th></tr>
                {% for name, count in outcomes %}
                <tr><td>{{ name }}</td><td>{{ count }}</td></tr>
                {% endfor %}
            </table>
        </div>
    </body>
    </html>
    """

    category_data = [
        (category_names.get(name, name), count)
        for name, count in category_counts.most_common()
    ]

    return render_template_string(
        html,
        total=total_crimes,
        lat=LAT,
        lng=LNG,
        date=DATE,
        percentage=round(percentage, 2),
        categories=category_data,
        outcomes=outcome_counts.most_common()
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
