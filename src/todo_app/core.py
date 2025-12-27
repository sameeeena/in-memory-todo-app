from dataclasses import dataclass
from typing import Dict, List, Optional

class TodoError(Exception):
    """Base exception for Todo app errors."""
    pass

class TaskNotFoundError(TodoError):
    """Raised when a task with a specific ID is not found."""
    def __init__(self, task_id: int):
        super().__init__(f"Task with ID {task_id} not found.")
        self.task_id = task_id

@dataclass
class TodoItem:
    id: int
    description: str
    completed: bool = False

class TodoList:
    def __init__(self, initial_tasks: Optional[List[TodoItem]] = None, start_id: int = 1):
        self._tasks: Dict[int, TodoItem] = {}
        if initial_tasks:
            for task in initial_tasks:
                self._tasks[task.id] = task
        self._next_id: int = start_id

    def add_task(self, description: str) -> TodoItem:
        """Adds a new task and returns it."""
        task = TodoItem(id=self._next_id, description=description)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_tasks(self) -> List[TodoItem]:
        """Returns all tasks."""
        return list(self._tasks.values())

    def mark_complete(self, task_id: int) -> TodoItem:
        """Marks a task as complete."""
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)
        
        task = self._tasks[task_id]
        task.completed = True
        return task

    def update_task(self, task_id: int, new_description: str) -> TodoItem:
        """Updates a task's description."""
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)
        
        task = self._tasks[task_id]
        task.description = new_description
        return task

    def delete_task(self, task_id: int) -> None:
        """Deletes a task."""
        if task_id not in self._tasks:
            raise TaskNotFoundError(task_id)
        
        del self._tasks[task_id]
