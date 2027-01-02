import json


student={
    "name": "Nishanth",
    "skills": ["Python","GIT","JSON"],
    "learning": True
}

json_data = json.dumps(student)

print(type(json_data))
print(json_data)

restored_data = json.loads(json_data)

print(type(restored_data))
print(restored_data["skills"][1])