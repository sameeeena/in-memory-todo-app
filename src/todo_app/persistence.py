import json
import os
from typing import List, Tuple, Optional
from datetime import date
from .core import TodoItem, Priority

class PersistenceManager:
    def __init__(self, file_path: str = "tasks.json"):
        self.file_path = file_path

    def save(self, tasks: List[TodoItem], next_id: int) -> None:
        """Saves tasks and the next ID to a JSON file."""
        data = {
            "next_id": next_id,
            "tasks": [
                {
                    "id": t.id, 
                    "description": t.description, 
                    "completed": t.completed,
                    "priority": t.priority.value,
                    "due_date": t.due_date.isoformat() if t.due_date else None
                }
                for t in tasks
            ]
        }
        with open(self.file_path, 'w') as f:
            json.dump(data, f, indent=4)

    def load(self) -> Tuple[List[TodoItem], int]:
        """Loads tasks and the next ID from a JSON file."""
        if not os.path.exists(self.file_path):
            return [], 1
        
        try:
            with open(self.file_path, 'r') as f:
                data = json.load(f)
            
            next_id = data.get("next_id", 1)
            tasks_data = data.get("tasks", [])
            tasks = []
            for t in tasks_data:
                due_date = None
                if t.get("due_date"):
                    due_date = date.fromisoformat(t["due_date"])
                
                tasks.append(TodoItem(
                    id=t["id"], 
                    description=t["description"], 
                    completed=t["completed"],
                    priority=Priority.from_str(t.get("priority", "medium")),
                    due_date=due_date
                ))
            return tasks, next_id
        except (json.JSONDecodeError, KeyError, TypeError):
            # If corrupted, return empty
            return [], 1