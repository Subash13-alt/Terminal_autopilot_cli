def generate_commands(task):

    task = task.lower()

    if "react" in task:
        return "CREATE_REACT_APP"

    elif "flask" in task:
        return "CREATE_FLASK_APP"

    elif "fastapi" in task:
        return "CREATE_FASTAPI_APP"

    else:
        return "GENERAL_TASK"