issue={
    "id":101,
    "Title":"Fix login button",
    "Status":"Open",
    "Priority":"High"
}

print("Issue ID: ",issue["id"])
print("Isssue Title: ",issue["Title"])
print("Status: ",issue["Status"])
issue["Status"]="Closed"

print("Updated status: ",issue["Status"])