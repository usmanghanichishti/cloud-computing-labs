import requests
from collections import Counter

# Get crime data
crime_url = "https://data.police.uk/api/crimes-street/all-crime?lat=51.52369&lng=-0.0395857&date=2020-11"

# Get category names
category_url = "https://data.police.uk/api/crime-categories?date=2020-11"

crime_response = requests.get(crime_url, timeout=20)
category_response = requests.get(category_url, timeout=20)

if crime_response.ok and category_response.ok:

    crimes = crime_response.json()
    categories = category_response.json()

    # Create category URL-to-name mapping
    category_names = {
        item["url"]: item["name"]
        for item in categories
    }

    # Count crimes by category
    crime_counts = Counter(
        crime["category"] for crime in crimes
    )

    print("Crime Categories and Counts:\n")

    for category, count in crime_counts.most_common():
        name = category_names.get(category, category)
        print(f"{name}: {count}")

    print("\nTotal Crime Incidents:", len(crimes))

    if crime_counts:
        highest = crime_counts.most_common(1)[0]
        print(
            "\nHighest Crime Category:",
            category_names.get(highest[0], highest[0])
        )
        print("Number of Crimes:", highest[1])

else:
    print("API Error")
    print("Crime API Status:", crime_response.status_code)
    print("Category API Status:", category_response.status_code)
