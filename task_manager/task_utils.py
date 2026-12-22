from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as e:
        print(f"Error: {e}")
        return
    tasks.append({
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    })
    print("Task added successfully!")

# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    else:
        print("Invalid task number.")

# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [(i, t) for i, t in enumerate(tasks) if not t["completed"]]
    if not pending:
        print("No pending tasks.")
        return
    for i, t in pending:
        print(f"{i + 1}. {t['title']} - {t['description']} (Due: {t['due_date']})")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0
    completed = sum(1 for t in tasks if t["completed"])
    progress = completed / len(tasks) * 100
    return progress