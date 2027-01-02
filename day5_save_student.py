import json

student={
    "name": "Nishanth",
    "skills": ["Python","Git","Json"],
    "learning": True
}

with open("student.json","w") as file:
    json.dump(student,file,indent=4)

print("The program is finsied")