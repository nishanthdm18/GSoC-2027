import json

import day5_persistent_tracker as tracker
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    tracker.FILE_NAME = folder + "/test_data.json"
    assert tracker.load_issues() == []
    print("Load issues test passed!")

    issues = [
        {"id": 1, "title": "Login bug", "status": "Open"},
        {"id": 2, "title": "API bug", "status": "Closed"}
    ]

    tracker.save_issues(issues)
    loaded_issues = tracker.load_issues()


    assert loaded_issues == issues
    assert len(loaded_issues) == 2
    assert loaded_issues[0]["status"] == "Open"
    print("Save and load issues test passed!")

    with open(tracker.FILE_NAME, "w") as file:
        file.write("Invalid JSON")

    try:
        tracker.load_issues()

    except json.JSONDecodeError:
        print("Corrupted JSON test passed!")

    else:
        raise AssertionError("Expected JSONDecodeError")

    print("All tracker tests passed!")