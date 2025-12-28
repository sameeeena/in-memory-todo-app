from dataclasses import dataclass
from typing import Dict, List, Optional
from enum import Enum
from datetime import date

class TodoError(Exception):
    """Base exception for Todo app errors."""
    pass

class TaskNotFoundError(TodoError):
    """Raised when a task with a specific ID is not found."""
    def __init__(self, task_id: int):
        super().__init__(f"Task with ID {task_id} not found.")
        self.task_id = task_id

class Priority:
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

    @staticmethod
    def from_str(value: Optional[str]) -> str:
        if value is None or (isinstance(value, str) and not value.strip()):
            return Priority.MEDIUM
        
        # Ensure it is a string
        val_str = str(value).strip()
        val_lower = val_str.lower()
        
        # Return lower case for standard ones, else preserved case
        if val_lower in [Priority.LOW, Priority.MEDIUM, Priority.HIGH]:
            return val_lower
        return val_str

@dataclass
class TodoItem:
    id: int
    description: str
    completed: bool = False
    priority: str = Priority.MEDIUM
    due_date: Optional[date] = None

class TodoList:
    def __init__(self, initial_tasks: Optional[List[TodoItem]] = None, start_id: int = 1):
        self._tasks: Dict[int, TodoItem] = {}
        if initial_tasks:
            for task in initial_tasks:
                self._tasks[task.id] = task
        self._next_id: int = start_id

    def add_task(self, description: str, priority: str = Priority.MEDIUM, due_date: Optional[date] = None) -> TodoItem:
        """Adds a new task and returns it."""
        task = TodoItem(
            id=self._next_id, 
            description=description, 
            priority=priority, 
            due_date=due_date
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_tasks(self, status: Optional[bool] = None, priority: Optional[str] = None) -> List[TodoItem]:
        """Returns all tasks, optionally filtered."""
        tasks = list(self._tasks.values())
        if status is not None:
            tasks = [t for t in tasks if t.completed == status]
        if priority is not None:
            tasks = [t for t in tasks if t.priority == priority]
        return tasks

    def search(self, keyword: str) -> List[TodoItem]:
        """Searches tasks by description."""
        keyword = keyword.lower()
        return [t for t in self._tasks.values() if keyword in t.description.lower()]

    def mark_complete(self, task_id: int) -> TodoItem:
        """Marks a task as complete."""
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)
        
        task = self._tasks[task_id]
        task.completed = True
        return task

    def update_task(self, task_id: int, new_description: Optional[str] = None, 
                   priority: Optional[str] = None, due_date: Optional[date] = None) -> TodoItem:
        """Updates a task's fields."""
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)
        
        task = self._tasks[task_id]
        if new_description is not None:
            task.description = new_description
        if priority is not None:
            task.priority = priority
        if due_date is not None:
            task.due_date = due_date
        return task

    def delete_task(self, task_id: int) -> None:
        """Deletes a task."""
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)
        
        del self._tasks[task_id]