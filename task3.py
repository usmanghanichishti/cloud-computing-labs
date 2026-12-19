import requests
from collections import Counter

url = "https://data.police.uk/api/crimes-street/all-crime?lat=51.52369&lng=-0.0395857&date=2026-06"

response = requests.get(url, timeout=20)

if response.ok:
    crimes = response.json()

    outcomes = []

    for crime in crimes:
        outcome = crime.get("outcome_status")

        if outcome is None:
            outcomes.append("No outcome recorded")
        else:
            outcomes.append(outcome.get("category", "Unknown"))

    outcome_counts = Counter(outcomes)

    print("Crime Outcome Analysis:\n")

    for outcome, count in outcome_counts.most_common():
        print(f"{outcome}: {count}")

    if outcome_counts:
        most_common = outcome_counts.most_common(1)[0]
        print("\nMost Common Outcome:", most_common[0])
        print("Number of Crimes:", most_common[1])

    no_outcome = outcome_counts.get("No outcome recorded", 0)
    total_crimes = len(crimes)

    if total_crimes > 0:
        percentage = (no_outcome / total_crimes) * 100
        print(f"\nCrimes with No Outcome: {percentage:.2f}%")

else:
    print("API Error:", response.status_code)
