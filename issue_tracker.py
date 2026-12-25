issues = []
next_id = 1


# 1. Create an issue
def add_issue(title):
    global next_id

    issue = {
        "id": next_id,
        "title": title,
        "status": "open"
    }

    issues.append(issue)
    next_id += 1
    print("Issue created successfully!")


# 2. Display all issues
def view_issues():
    if not issues:
        print("No issues available!")
        return

    for issue in issues:
        print("ID:", issue["id"])
        print("Title:", issue["title"])
        print("Status:", issue["status"])
        print("--------------------")


# 3. Search for an issue
def search_issue(issue_id):
    for issue in issues:
        if issue["id"] == issue_id:
            print("Issue found!")
            print("ID:", issue["id"])
            print("Title:", issue["title"])
            print("Status:", issue["status"])
            return

    print("Issue not found!")


# 4. Close an issue
def close_issue(issue_id):
    for issue in issues:
        if issue["id"] == issue_id:
            if issue["status"] == "closed":
                print("Issue is already closed!")
            else:
                issue["status"] = "closed"
                print("Issue closed successfully!")
            return

    print("Issue not found!")


# 5. Reopen an issue
def reopen_issue(issue_id):
    for issue in issues:
        if issue["id"] == issue_id:
            if issue["status"] == "open":
                print("Issue is already open!")
            else:
                issue["status"] = "open"
                print("Issue reopened successfully!")
            return

    print("Issue not found!")


# 6. Delete an issue
def delete_issue(issue_id):
    for issue in issues:
        if issue["id"] == issue_id:
            issues.remove(issue)
            print("Issue deleted successfully!")
            return

    print("Issue not found!")


# 7. Display statistics
def issue_statistics():
    open_count = 0
    closed_count = 0

    for issue in issues:
        if issue["status"] == "open":
            open_count += 1
        else:
            closed_count += 1

    print("Total issues:", len(issues))
    print("Open issues:", open_count)
    print("Closed issues:", closed_count)


# 8. Interactive menu
def main():
    while True:
        print("\n===== ISSUE TRACKER =====")
        print("1. Create issue")
        print("2. View all issues")
        print("3. Search issue")
        print("4. Close issue")
        print("5. Reopen issue")
        print("6. Delete issue")
        print("7. Issue statistics")
        print("8. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                title = input("Enter issue title: ").strip()

                if title:
                    add_issue(title)
                else:
                    print("Title cannot be empty!")

            elif choice == "2":
                view_issues()

            elif choice == "3":
                issue_id = int(input("Enter issue ID: "))
                search_issue(issue_id)

            elif choice == "4":
                issue_id = int(input("Enter issue ID: "))
                close_issue(issue_id)

            elif choice == "5":
                issue_id = int(input("Enter issue ID: "))
                reopen_issue(issue_id)

            elif choice == "6":
                issue_id = int(input("Enter issue ID: "))
                delete_issue(issue_id)

            elif choice == "7":
                issue_statistics()

            elif choice == "8":
                print("Thank you for using Issue Tracker!")
                break

            else:
                print("Invalid choice! Try again.")

        except ValueError:
            print("Please enter a valid numeric ID!")


if __name__ == "__main__":
    main()