import json

issues = [
    {"id": 101, "title": "Login bug", "status": "Open"},
    {"id": 102, "title": "UI bug", "status": "Closed"},
    {"id": 103, "title": "API error", "status": "Open"},
    {"id": 104, "title": "Database bug", "status": "Open"}
]

with open("multiple_issues.json", "w") as file:
    json.dump(issues, file, indent=4)

with open("multiple_issues.json", "r") as file:
    saved_issues = json.load(file)

print("Total issues:", len(saved_issues))

for issue in saved_issues:
         if issue["status"]== "Open":
               print(issue["id"], issue["title"], issue["status"])