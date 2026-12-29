# Day 4 - Lists of Dictionaries

issues = [
    {
        "id": 101,
        "title": "Fix login button",
        "status": "Open"
    },
    {
        "id": 102,
        "title": "Improve documentation",
        "status": "Open"
    },
    {
        "id": 103,
        "title": "Fix registration error",
        "status": "Closed"
    }
]

print("Total issues:", len(issues))
print("---All issues---")
for issue in issues:
    print("ID: ",issue["id"])
    print("Title: ",issue["title"])
    print("Status: "),issue["status"]
    print("----------------__----------\n")


def search_issue(issue_id):
    for issue in issues:
        if issue["id"]==issue_id:
            print("Issue found!")
            print("Title: ",issue["title"])
            print("Status: ",issue["status"])
            return
    print("Not Found!")


search_issue(101)
search_issue(102)
search_issue(999)

def update_issue(issue_id,new_status):
    for issue in issues:
        if issue["id"]==issue_id:
            issue["status"]=new_status
            print("\nIsssue is successsfully updated")

update_issue(101,"Closed")
search_issue(101)

new_issue={
    "id":105,
    "title":"Improve Homepage UI",
    "status":"Open"
}

issues.append(new_issue)
print(len(issues))

def count_open_issues(issues):
    count = 0

    for issue in issues:
        if issue["status"] == "Open":
            count += 1

    return count


print("Total open issues:", count_open_issues(issues))

def get_open_issues(issues):
    open_issues = []

    for issue in issues:
        if issue["status"] == "Open":
            open_issues.append(issue)

    return open_issues


result = get_open_issues(issues)

print("Open Issues:")
for issue in result:
    print(issue["id"], "-", issue["title"])