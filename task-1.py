# task-1.py
# Fetch live user data from a public API and display it using pandas

import requests
import pandas as pd

# Public API endpoint - returns 30 fake users
url = "https://dummyjson.com/users?limit=30"

print("Fetching data from API...")
response = requests.get(url)

print(f"Status Code: {response.status_code}")

# Parse JSON response
raw = response.json()
users = raw["users"]

# Build a flat table with only the fields we care about
records = []
for user in users:
    records.append({
        "id":         user["id"],
        "first_name": user["firstName"],
        "last_name":  user["lastName"],
        "age":        user["age"],
        "gender":     user["gender"],
        "email":      user["email"],
        "phone":      user["phone"],
        "department": user["company"]["department"],
        "city":       user["address"]["city"],
        "country":    user["address"]["country"],
    })

df = pd.DataFrame(records)

print("\n--- First 5 Rows ---")
print(df.head())

print("\n--- DataFrame Info ---")
print(df.info())

print("\n--- Age Statistics ---")
print(df["age"].describe())

print("\n--- Users by Department ---")
print(df["department"].value_counts())
