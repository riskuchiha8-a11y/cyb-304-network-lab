# task-5.py
# Clean the network_logs.csv dataset and export the result

import pandas as pd

# Load raw log data
logs = pd.read_csv("network_logs.csv")

print("=== DATA CLEANING — NETWORK LOGS ===\n")
print(f"Original record count : {len(logs)}")

# ── Step 1: Show missing values ──────────────────────────────────────────────
print("\n--- Missing Values per Column ---")
print(logs.isnull().sum())

# ── Step 2: Drop rows where critical fields are missing ──────────────────────
critical_cols = ["id", "timestamp", "source_ip", "dest_ip", "protocol", "action"]
before = len(logs)
logs.dropna(subset=critical_cols, inplace=True)
print(f"\nRows dropped (missing critical fields): {before - len(logs)}")

# ── Step 3: Fill optional missing values with sensible defaults ───────────────
logs["port"].fillna(0, inplace=True)
logs["bytes_transferred"].fillna(0, inplace=True)
logs["duration_ms"].fillna(0, inplace=True)

# ── Step 4: Normalise the action column to uppercase ─────────────────────────
logs["action"] = logs["action"].str.upper().str.strip()

# ── Step 5: Remove duplicate rows ────────────────────────────────────────────
before = len(logs)
logs.drop_duplicates(inplace=True)
print(f"Duplicate rows removed : {before - len(logs)}")

# ── Step 6: Flag suspicious entries (DENY on sensitive ports) ────────────────
sensitive_ports = [22, 23, 3306, 5432, 21]
logs["suspicious"] = (
    (logs["action"] == "DENY") &
    (logs["port"].astype(int).isin(sensitive_ports))
)
suspicious_count = logs["suspicious"].sum()
print(f"Suspicious entries flagged : {suspicious_count}")

# ── Step 7: Export clean data ────────────────────────────────────────────────
logs.to_csv("cleaned_logs.csv", index=False)
print(f"\nCleaned record count : {len(logs)}")
print("Saved to: cleaned_logs.csv")

print("\n--- Preview of Cleaned Data ---")
print(logs.head(10).to_string(index=False))
