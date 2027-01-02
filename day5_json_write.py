import json

issue = {
    "id": 101,
    "title": "Login bug",
    "status": "Open"
}

with open("issues.json", "w") as file:
    json.dump(issue, file, indent=4)

print("Issue saved successfully!")