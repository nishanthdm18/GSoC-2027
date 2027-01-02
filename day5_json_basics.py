import json

issue = {
    "id": 101,
    "title": "Login bug",
    "resolved": False,
    "assignee": None
}

print("Before serialization:")
print(issue)
print(type(issue))

json_data = json.dumps(issue)

print("After serialization:")
print(json_data)
print(type(json_data))

print(issue["id"])
print(json_data[0])

print("After deserilalizing")

restored_data=json.loads(json_data)
print(type(restored_data))
print(restored_data["id"])
