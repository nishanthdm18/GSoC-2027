issues=["fix login button",
       "Improve documentation",
       "Fix registatration error"
       ]
print("All issues: ",issues)

print("First issues: ",issues[0])
print("Second issues: ",issues[1])
print("Last issues: ",issues[-1])

print("Total issues: ",len(issues))

issues=["login bug", "Signup bug"]

issues.append("Payment bug")
print("After adding: ", issues)

issues.remove("Signup bug")
print("After removing",issues)

issues[0]="Login bug fixed"
print("After updating",issues)

for issue in issues:
    print("Issue",issue)


Tasks=[
    "Prep",
    "Practice",
    "Contribute",
    "Selected",
]

print("First task: ",Tasks[0])

Tasks.append("Work")
print("After ading: ",Tasks)

Tasks.remove("Practice")
print("After removing: ",Tasks)

for Task in Tasks:
    print("Task: ",Task)

print("Total remaining tasks:",len(Tasks))