def create_plan(task):

    task = task.lower()

    if "react" in task:
        return [
            "Create React project structure",
            "Generate source files",
            "Generate package.json",
            "Verify project"
        ]

    if "flask" in task:
        return [
            "Create Flask project",
            "Generate app.py",
            "Generate requirements",
            "Verify project"
        ]

    if "fastapi" in task:
        return [
            "Create FastAPI project",
            "Generate routes",
            "Verify project"
        ]

    return [
        "Analyze task",
        "Generate workflow",
        "Execute workflow"
    ]