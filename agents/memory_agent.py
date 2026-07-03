import json
from pathlib import Path

FILE = Path("memory/task_history.json")

def save_task(task, success):

    FILE.parent.mkdir(exist_ok=True)

    if not FILE.exists():
        FILE.write_text("[]")

    data = json.loads(FILE.read_text())

    data.append({
        "task": task,
        "success": success
    })

    FILE.write_text(
        json.dumps(data, indent=4)
    )