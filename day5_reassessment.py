import json

# 1. Create a list containing three employee dictionaries with ID, name, and salary
employees = [
    {"id": 101, "name": "Aarav", "salary": 55000},
    {"id": 102, "name": "Diya", "salary": 62000},
    {"id": 103, "name": "Rohan", "salary": 48000}
]

filename = "employees.json"

# 2. Save the list into employees.json
with open(filename, "w") as file:
    json.dump(employees, file, indent=4)
print("Employee data successfully saved to employees.json.\n")

# 3. Read the data from the JSON file & 4. Handle FileNotFoundError and JSONDecodeError
try:
    with open(filename, "r") as file:
        loaded_employees = json.load(file)

    # 5. Display the total employees and average salary
    total_employees = len(loaded_employees)

    if total_employees > 0:
        total_salary = sum(emp["salary"] for emp in loaded_employees)
        average_salary = total_salary / total_employees
    else:
        average_salary = 0

    print(f"Total Employees: {total_employees}")
    print(f"Average Salary: {average_salary:.2f}")

except FileNotFoundError:
    print(f"Error: The file '{filename}' was not found.")
except json.JSONDecodeError:
    print(f"Error: Failed to decode JSON from '{filename}'. The file may be corrupted or empty.")