import json

# Python dictionary
data = {
    "name": "Beknur",
    "age": 18,
    "city": "Almaty"
}

# Convert Python to JSON
json_data = json.dumps(data)
print("JSON string:", json_data)

# Parse JSON
parsed = json.loads(json_data)
print("Parsed JSON:", parsed)

# Write JSON to file
with open("data.json", "w") as file:
    json.dump(data, file, indent=4)

# Read JSON from file
with open("data.json", "r") as file:
    loaded_data = json.load(file)

print("Loaded from file:", loaded_data)