import json
FILE_NAME = "assessment_student.json"

def load_students():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Invalid JSON data.")
        raise

def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def add_student(students):
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return
    try:
        marks = float(input("Enter student marks: "))
    except ValueError:
        print("Please enter a valid number for marks.")
        return
    if not (0 <= marks <= 100):
        print("Marks should be between 0 and 100.")
        return

    new_student = {
        "id": len(students) + 1,
        "name": name,
        "marks": marks
    }
    students.append(new_student)
    save_students(students)
    print("Student added successfully!")

def display_students(students):
    if not students:
        print("No students found.")
        return

    print("=== ALL STUDENTS ===")

    for student in students:
        print(f"ID: {student['id']}")
        print(f"Name: {student['name']}")
        print(f"Marks: {student['marks']}")
        print("--------------------")

def search_student(students):
    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for student in students:
        if student["id"] == student_id:
            print(f"ID: {student['id']}")
            print(f"Name: {student['name']}")
            print(f"Marks: {student['marks']}")
            return

    print("Student not found.")

def update_student_marks(students):
    try:
        student_id = int(input("Enter student ID: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for student in students:
        if student["id"] == student_id:
            try:
                new_marks = float(input("Enter new marks: "))
            except ValueError:
                print("Please enter a valid number for marks.")
                return
            if not (0 <= new_marks <= 100):
                print("Marks should be between 0 and 100.")
                return
            student["marks"] = new_marks
            save_students(students)
            print("Student marks updated successfully!")
            return

    print("Student not found.")

def student_statistics(students):
    if not students:
        print("No students found.")
        return

    marks = [student["marks"] for student in students]
    total = len(students)
    average = sum(marks) / total
    highest = max(marks)
    lowest = min(marks)

    print("=== STUDENT STATISTICS ===")
    print(f"Total Students: {total}")
    print(f"Average Marks: {average:.2f}")
    print(f"Highest Marks: {highest}")
    print(f"Lowest Marks: {lowest}")

def main():
    students = load_students()

    while True:
        print("\n=== STUDENT MANAGEMENT SYSTEM ===")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search student")
        print("4. Update student marks")
        print("5. Student statistics")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student_marks(students)
        elif choice == "5":
            student_statistics(students)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()