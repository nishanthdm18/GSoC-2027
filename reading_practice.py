with open("goals.txt","w") as file:
    file.write("My Goal:GSoC 2027\n")
    file.write("Language:Python\n")
    file.write("Oraganization:Oppia\n")


with open("goals.txt","r") as file:
    first_line=file.readline()
    second_line=file.readline()

print("First line: ",first_line.strip())
print("Second line: ",second_line.strip())

with open("goals.txt", "r") as file:
    lines = file.readlines()

print("All lines:")
for line in lines:
    print(line.strip())

