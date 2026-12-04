import json

response = '{"action": "add_interest"'  # Invalid JSON

try:
    data = json.loads(response)
except json.JSONDecodeError:
    print("Invalid JSON response")

response = '{"action": "add_interest"}'

data = json.loads(response)

if "action" not in data or "value" not in data:
    print("Missing required keys")