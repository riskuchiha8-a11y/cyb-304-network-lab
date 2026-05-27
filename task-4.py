# task-4.py
# Parse network device configuration from an XML file using ElementTree

import xml.etree.ElementTree as ET

# Parse the XML file
tree = ET.parse("network_config.xml")
root = tree.getroot()

print("=== NETWORK DEVICE CONFIGURATION ===\n")
print(f"Config version : {root.attrib.get('version', 'N/A')}")
print(f"Last updated   : {root.attrib.get('last_updated', 'N/A')}\n")

devices = root.findall("device")
print(f"Total devices found: {len(devices)}\n")

# Iterate over every device and print its details
for device in devices:
    device_id   = device.attrib.get("id", "?")
    name        = device.findtext("name", default="N/A")
    device_type = device.findtext("type", default="N/A")
    ip          = device.findtext("ip", default="N/A")
    status      = device.findtext("status", default="N/A")
    location    = device.findtext("location", default="N/A")
    os_version  = device.findtext("os_version", default="N/A")

    print(f"Device #{device_id} — {name}")
    print(f"  Type       : {device_type}")
    print(f"  IP Address : {ip}")
    print(f"  Status     : {status}")
    print(f"  Location   : {location}")
    print(f"  OS Version : {os_version}")
    print()

# Count active vs inactive
active   = sum(1 for d in devices if d.findtext("status") == "active")
inactive = len(devices) - active
print(f"--- Device Status Summary ---")
print(f"  Active   : {active}")
print(f"  Inactive : {inactive}")
