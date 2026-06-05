from datetime import datetime
from typing import List, Dict, Any

Task = Dict[str, Any]


def validate_title(title: str) -> bool:
    """A valid title is a non-empty string after trimming whitespace."""
    return isinstance(title, str) and len(title.strip()) > 0


def validate_index(index: int, tasks: List[Task]) -> bool:
    """A valid index refers to an existing task in the list."""
    return isinstance(index, int) and 0 <= index < len(tasks)


def validate_due_date(due_date: str) -> bool:
    """Due date must be a valid date string in YYYY-MM-DD format."""
    if not isinstance(due_date, str):
        return False
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        return False
