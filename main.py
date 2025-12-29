import json
from parser.loader import extract

with open("logs/PT1H.json", "r") as logs:
    data = json.load(logs)

flow_tuples = extract(data)

print(len(flow_tuples))
print(flow_tuples[:3])