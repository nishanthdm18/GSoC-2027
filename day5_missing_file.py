import json

try:
    with open("multiple_issues.json","r") as file:
        issues=json.load(file)

except FileNotFoundError:
    print("File not found,Starting with empty issue")
    issues=[]

print("Total issues: ",len(issues))
print(issues)
