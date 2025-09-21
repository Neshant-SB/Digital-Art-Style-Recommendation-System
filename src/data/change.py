import json

# Load the JSON file
file_path = "X:/Projects/digital-art-style-recommendations/src/data/style_data.json"
with open(file_path, 'r') as file:
    data = json.load(file)

# Update the "name" field for each object
for item in data:
    if "name" in item:
        item["name"] += " art style"

# Save the updated JSON back to the same file (in-place modification)
with open(file_path, 'w') as file:
    json.dump(data, file, indent=4)

print("Updated 'name' fields successfully!")