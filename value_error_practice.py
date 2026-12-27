try:
    age=int(input("Enter your age: "))
    print("Your age is : ",age)

except ValueError:
    print("Error:Please enter the valide number!")
    print("Program finished")   