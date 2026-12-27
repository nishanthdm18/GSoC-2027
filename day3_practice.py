file = open("notes.txt", "w")

file.write("I am preparing for GSoC 2027")

file.close()

print("File created successfully!")

# 

with open("student.txt","w") as file:
    file.write("Name:nishanth\n")
    file.write("Goal:GSoc 2027\n")
    file.write("Langage:Python\n")

    print("Student deatails saved!")

with open("student.txt","r") as file:
    content=file.read()

    print("\nNotes: ")
    print(content)

with open("student.txt","r") as file:
    content=file.read()

    print("\nStudent Details: ")
    print(content)

with open("student.txt","a") as file:
    file.write("Status:Learning Python\n")

with open("student.txt","r") as file:
    content=file.read()

print("Updated Student Deatails")
print(content)       