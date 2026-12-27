try:
    with open("missing.txt", "r") as file:# try:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("Error: File does not exist!")

print("Program continues running.")

