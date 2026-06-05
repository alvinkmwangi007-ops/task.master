from datetime import datetime
from typing import Dict, List, Any
from validation import validate_title, validate_index, validate_due_date

Task = Dict[str, Any]


def create_task(title: str, description: str, due_date: str) -> Task:
    """Create a task dictionary from validated inputs."""
    return {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": datetime.strptime(due_date, "%Y-%m-%d"),
        "completed": False,
    }


def add_task(tasks: List[Task], title: str, description: str, due_date: str) -> bool:
    """Validate input and add a task to the task list."""
    if validate_title(title) and validate_due_date(due_date):
        tasks.append(create_task(title, description, due_date))
        print("Task added successfully!")
        return True

    print("Invalid task input.")
    return False


def mark_task_complete(tasks: List[Task], index: int) -> bool:
    """Mark the task at the provided index as complete."""
    if validate_index(index, tasks):
        tasks[index]["completed"] = True
        print("Task marked as complete!")
        return True

    print("Invalid index.")
    return False


def view_pending_tasks(tasks: List[Task]) -> List[Task]:
    """Display and return pending tasks."""
    pending = [task for task in tasks if not task["completed"]]
    if pending:
        print("Pending Tasks:")
        for i, task in enumerate(pending):
            print(f"{i}. {task['title']} (Due: {task['due_date'].strftime('%Y-%m-%d')})")
    else:
        print("No pending tasks!")
    return pending


def track_progress(tasks: List[Task]) -> float:
    """Return the completion percentage for the current task list."""
    if not tasks:
        return 0.0
    completed = sum(1 for task in tasks if task["completed"])
    return (completed / len(tasks)) * 100.0
