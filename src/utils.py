"""
Todo App - Utility functions
"""
from typing import List
from .models import Task


def format_task_display(task: Task, index: int = None) -> str:
    """Format a task for display in the UI"""
    status_emoji = {
        'pending': '☐',
        'in_progress': '🔄',
        'completed': '☑'
    }

    status = status_emoji.get(task.status.value, '☐')
    task_id = f"{task.id:08d}"  # Format ID as 8-digit number

    if index is not None:
        return f"{index}. {status} [{task_id[:8]}] {task.title}"
    else:
        return f"{status} [{task_id[:8]}] {task.title}"


def format_task(task: Task) -> str:
    """Format a task for display (legacy function)"""
    status_emoji = {
        'pending': '⏳',
        'in_progress': '🔄',
        'completed': '✅'
    }

    status = status_emoji.get(task.status.value, '⏳')
    return f"{status} [{task.id}] {task.title} - {task.status.value}"


def find_task_by_id(tasks: List[Task], task_id: int) -> Task:
    """Find a task by its ID"""
    for task in tasks:
        if task.id == task_id:
            return task
    return None


def get_next_task_id(tasks: List[Task]) -> int:
    """Get the next available task ID"""
    if not tasks:
        return 1
    return max(task.id for task in tasks) + 1


def get_user_confirmation(prompt: str) -> bool:
    """Get yes/no confirmation from user"""
    while True:
        response = input(f"{prompt} (y/n): ").strip().lower()
        if response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' for yes or 'n' for no.")


def clear_screen() -> None:
    """Clear the terminal screen"""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')