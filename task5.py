import requests
import requests_cache
import time

# Enable SQLite caching for 10 hours
requests_cache.install_cache(
    "crime_api_cache",
    backend="sqlite",
    expire_after=36000
)

url = "https://data.police.uk/api/crimes-street/all-crime?lat=51.52369&lng=-0.0395857&date=2026-06"

# First API request
print("First Request:")
start = time.time()

response = requests.get(url, timeout=20)

end = time.time()

print("Status Code:", response.status_code)
print("Total Crimes:", len(response.json()) if response.ok else "Error")
print("Time Taken:", round(end - start, 4), "seconds")
print("From Cache:", response.from_cache)

# Second API request
print("\nSecond Request:")
start = time.time()

response = requests.get(url, timeout=20)

end = time.time()

print("Status Code:", response.status_code)
print("Total Crimes:", len(response.json()) if response.ok else "Error")
print("Time Taken:", round(end - start, 4), "seconds")
print("From Cache:", response.from_cache)
