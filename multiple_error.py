# try:
#     filename=input("Enter the filename: ")

#     with open(filename,"r") as file:
#         content=file.read()

#         number=int(input("ENter the number: "))
#         print(content)
#         print("Number: ",number)

# except FileNotFoundError:
#     print("Error:File not found!")
ß
# except ValueError:
#     print("Error:Invalid number!")            

# print("Program Finished")    

#finally-these block execute whether an exception occurs or not

try:
    number=int(input("Enter the number: "))
    print("Number: ",number)

except ValueError:
    print("Error:Invalid number")

finally:
    print("Execution completed")    