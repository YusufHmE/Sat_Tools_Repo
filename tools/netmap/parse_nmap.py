import xml.etree.ElementTree as ET
import json
import sys

if len(sys.argv) < 2:
    print("Usage: parse_nmap.py nmap.xml")
    sys.exit(1)

tree = ET.parse(sys.argv[1])
root = tree.getroot()

inventory = []

for host in root.findall("host"):
    addr = host.find("address")
    if addr is None:
        continue

    host_entry = {
        "ip": addr.attrib.get("addr"),
        "ports": []
    }

    ports = host.find("ports")
    if ports:
        for port in ports.findall("port"):
            state = port.find("state")
            if state is not None and state.attrib.get("state") == "open":
                service = port.find("service")
                host_entry["ports"].append({
                    "port": port.attrib.get("portid"),
                    "protocol": port.attrib.get("protocol"),
                    "service": service.attrib.get("name") if service is not None else None
                })

    inventory.append(host_entry)

with open("inventory.json", "w") as f:
    json.dump(inventory, f, indent=2)

print("Wrote inventory.json")
