issue = {
    "id": 102,
    "title": "Fix registration error",
    "status": "Open",
    "priority": "High"
}

# Step 1: Display issue information
print("Issue:", issue["title"])
print("Status:", issue["status"])

# Step 2: Update issue status
issue["status"] = "In Progress"

# Step 3: Add a developer
issue["assignee"] = "Nishanth"

# Step 4: Remove priority
issue.pop("priority")

# Step 5: Display updated information
print("\nUpdated Issue Details")

for key, value in issue.items():
    print(key, ":", value)