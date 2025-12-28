"""
Todo App - Task Manager
"""
from typing import List, Optional
from datetime import datetime
from .models import Task, TaskStatus
from .utils import get_next_task_id


class TaskManager:
    """Manages todo tasks in memory"""

    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task to the list"""
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        task_id = get_next_task_id(self._tasks)
        task = Task(
            id=task_id,
            title=title,
            description=description
        )
        self._tasks.append(task)
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID"""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_task_by_id(self, task_id_str: str) -> Optional[Task]:
        """Get a task by its ID string (first 8 chars or full)"""
        try:
            # Try to convert to int directly
            task_id = int(task_id_str)
        except ValueError:
            # If it's not an integer, we might need to handle partial IDs
            # For now, just try to convert the first part if it looks like an int
            try:
                task_id = int(task_id_str[:8])  # Take first 8 characters and convert to int
            except ValueError:
                return None

        return self.get_task(task_id)

    def get_task_by_partial_id(self, task_id_str: str) -> Optional[Task]:
        """Get a task by partial ID matching (first 8 chars)"""
        # Try exact match first
        try:
            task_id = int(task_id_str)
            return self.get_task(task_id)
        except ValueError:
            pass

        # Try partial match (first 8 chars)
        try:
            partial_id = task_id_str[:8]
            for task in self._tasks:
                if str(task.id)[:8] == partial_id:
                    return task
        except:
            pass

        return None

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks"""
        return self._tasks.copy()

    def update_task(self, task_id: int, title: str = None, description: str = None,
                   status: TaskStatus = None, completed: bool = None) -> Optional[Task]:
        """Update a task's properties"""
        task = self.get_task(task_id)
        if not task:
            return None

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if status is not None:
            task.status = status
            if status == TaskStatus.COMPLETED and task.completed_at is None:
                task.completed_at = datetime.now()
            elif status != TaskStatus.COMPLETED:
                task.completed_at = None
        if completed is not None:
            task.completed = completed
            if completed:
                task.status = TaskStatus.COMPLETED
                task.completed_at = datetime.now()
            else:
                task.status = TaskStatus.PENDING
                task.completed_at = None

        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID"""
        task = self.get_task(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def toggle_task_status(self, task_id_str: str) -> Task:
        """Toggle a task's status between completed and pending"""
        task = self.get_task_by_id(task_id_str)
        if not task:
            raise ValueError(f"Task not found with ID: {task_id_str}")

        # Toggle the completed status
        task.completed = not task.completed

        # Update the status enum accordingly
        if task.completed:
            task.status = TaskStatus.COMPLETED
            task.completed_at = datetime.now()
        else:
            task.status = TaskStatus.PENDING
            task.completed_at = None

        return task

    def mark_task_completed(self, task_id: int) -> Optional[Task]:
        """Mark a task as completed"""
        return self.update_task(task_id, status=TaskStatus.COMPLETED)

    def mark_task_in_progress(self, task_id: int) -> Optional[Task]:
        """Mark a task as in progress"""
        return self.update_task(task_id, status=TaskStatus.IN_PROGRESS)

    def mark_task_pending(self, task_id: int) -> Optional[Task]:
        """Mark a task as pending"""
        return self.update_task(task_id, status=TaskStatus.PENDING)

    def get_tasks_by_status(self, status: TaskStatus) -> List[Task]:
        """Get all tasks with a specific status"""
        return [task for task in self._tasks if task.status == status]