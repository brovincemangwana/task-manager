from datetime import datetime

def validate_task_title(title):
    title = title.strip()
    if len(title) == 0:
        raise ValueError("Title cannot be empty.")
    return True

def validate_task_description(description):
    description = description.strip()
    if len(description) == 0:
        raise ValueError("Description cannot be empty.")
    return True

def validate_due_date(due_date):
    due_date = due_date.strip()
    if len(due_date) != 10:
        raise ValueError("Invalid due date. Use format YYYY-MM-DD.")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid due date. Use format YYYY-MM-DD.")
    return True
