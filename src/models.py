"""
Todo App - Data models
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from enum import Enum


class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


@dataclass
class Task:
    """Represents a todo task"""
    id: int
    title: str
    description: str = ""
    status: TaskStatus = TaskStatus.PENDING
    created_at: datetime = None
    completed_at: Optional[datetime] = None
    completed: bool = False  # Added for backward compatibility with the new main.py

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
        # Set completed based on status for backward compatibility
        if self.status == TaskStatus.COMPLETED:
            self.completed = True