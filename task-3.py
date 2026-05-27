# task-3.py
# Parse and display security alerts from a JSON file

import json

# Open and load the JSON file
with open("security_alerts.json", "r") as f:
    data = json.loads(f.read())

alerts = data["alerts"]

print("=== SECURITY ALERTS REPORT ===\n")
print(f"Total alerts loaded: {len(alerts)}\n")

# Iterate and display each alert
for alert in alerts:
    status = "RESOLVED" if alert["resolved"] else "OPEN"
    print(f"[{alert['severity']}] Alert #{alert['id']} — {alert['type']}")
    print(f"  Source IP : {alert['source_ip']}")
    print(f"  Target    : {alert['target']}")
    print(f"  Timestamp : {alert['timestamp']}")
    print(f"  Attempts  : {alert['attempts']}")
    print(f"  Status    : {status}")
    print()

# Count by severity
severity_count = {}
for alert in alerts:
    sev = alert["severity"]
    severity_count[sev] = severity_count.get(sev, 0) + 1

print("--- Alerts by Severity ---")
for sev, count in sorted(severity_count.items()):
    print(f"  {sev}: {count}")

# Count unresolved
unresolved = [a for a in alerts if not a["resolved"]]
print(f"\nUnresolved alerts: {len(unresolved)}")
