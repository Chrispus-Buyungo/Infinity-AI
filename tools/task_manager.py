import json
import os

TASK_FILE = "tasks.json"

def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as f:
            return json.load(f)
    return []

def save_task(task):
    tasks = load_tasks()
    tasks.append(task)
    with open(TASK_FILE, "w") as f:
        json.dump(tasks, f, indent=2)
    return "Task saved."