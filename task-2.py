# task-2.py
# Load and explore the network_logs.csv dataset using pandas

import pandas as pd

# Load the CSV file
logs = pd.read_csv("network_logs.csv")

print("=== NETWORK LOG EXPLORER ===\n")

print("--- First 5 Records ---")
print(logs.head())

print("\n--- Dataset Info (columns, types, non-null counts) ---")
print(logs.info())

print("\n--- Summary Statistics ---")
print(logs.describe(include="all"))

print("\n--- Action Breakdown (ALLOW vs DENY) ---")
print(logs["action"].value_counts())

print("\n--- Protocol Distribution ---")
print(logs["protocol"].value_counts())

print("\n--- Top 5 Source IPs ---")
print(logs["source_ip"].value_counts().head(5))

print("\n--- Average Bytes Transferred per Protocol ---")
print(logs.groupby("protocol")["bytes_transferred"].mean().round(2))
