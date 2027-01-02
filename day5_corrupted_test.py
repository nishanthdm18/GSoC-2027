import json

try:
    with open("day5_corrupted_test.json", "r") as file:
        issues = json.load(file)

except FileNotFoundError:
    print("File not found.")
    issues = []

except json.JSONDecodeError:
    print("Invalid JSON data.")
    raise

print(issues)