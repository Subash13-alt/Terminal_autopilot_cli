def calculate_risk(task):

    dangerous = [
        "delete",
        "remove",
        "shutdown",
        "format"
    ]

    task = task.lower()

    for word in dangerous:

        if word in task:

            return "HIGH"

    return "LOW"