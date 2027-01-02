import dis
import json

FILE_NAME="tracker_data.json"

def load_issues():
    try:
        with open(FILE_NAME,"r") as file:
            return json.load(file)

    except FileNotFoundError:
        return[]

    except json.JSONDecodeError:
        print("Invalid JSON data.")
        raise

def save_issues(issues):
    with open(FILE_NAME,"w") as file:
        json.dump(issues,file,indent=4)



def add_issue(issues):
    title=input("Enter issue title: ").strip()

    if not title:
        print("Title cannot be empty!")
        return
    new_issue ={
        "id": len(issues)+1,
        "title": title,
        "status": "Open"
    }
    issues.append(new_issue)
    save_issues(issues)
    print("Issue added successfully!")



def display_issues(issues):
    if  not issues:
        print("No issues found.")
        return
    print("=== ALL ISSUES ===")

    for issue in issues:
        print(f"ID: {issue['id']}")
        print(f"Title: {issue['title']}")
        print(f"Status: {issue['status']}")

        print("-" * 24)


def search_issue(issues):
    try:
        issue_id = int(input("Enter issue ID: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for issue in issues:
        if issue["id"] == issue_id:
            print(f"ID: {issue['id']}")
            print(f"Title: {issue['title']}")
            print(f"Status: {issue['status']}")
            return

    print("Issue not found.")

def update_issue_status(issues):
    try:
        issue_id = int(input("Enter issue ID: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for issue in issues:
        if issue["id"] == issue_id:
            new_status = input(
                "Enter status (Open/Closed): "
            ).strip().capitalize()

            if new_status not in ["Open", "Closed"]:
                print("Invalid status.")
                return

            issue["status"] = new_status
            save_issues(issues)

            print("Status updated successfully!")
            return

    print("Issue not found.")

def display_open_issues(issues):
    open_issues= []

    for issue in issues:
        if issue["status"] == "Open":
            open_issues.append(issue)

    if not open_issues:
        print("No open issues found. ")
        return

    display_issues(open_issues)

def issue_statistics(issues):
    total_issues = len(issues)
    open_issues = sum(1 for issue in issues if issue["status"] == "Open")
    closed_issues = total_issues - open_issues

    print("=== ISSUE STATISTICS ===")
    print(f"Total Issues: {total_issues}")
    print(f"Open Issues: {open_issues}")
    print(f"Closed Issues: {closed_issues}")

    rate = (closed_issues / total_issues * 100) if total_issues > 0 else 0
    print(f"Closed Rate: {rate:.2f}%")






def main():
    issues = load_issues()

    while True:
        print("\n====== ISSUE TRACKER ======")
        print("1. Add issue")
        print("2. Display all issues")
        print("3. Search issue")
        print("4. Update issue status")
        print("5. Display open issues")
        print("6. Issue Statistics")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_issue(issues)

        elif choice == "2":
            display_issues(issues)

        elif choice == "3":
            search_issue(issues)

        elif choice == "4":
            update_issue_status(issues)

        elif choice == "5":
            display_open_issues(issues)

        elif choice == "6":
            issue_statistics(issues)


        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()