import json
import os
import pytest
from todo_app.core import TodoItem
from todo_app.persistence import PersistenceManager

@pytest.fixture
def temp_file(tmp_path):
    return str(tmp_path / "tasks.json")

def test_save_tasks(temp_file):
    pm = PersistenceManager(temp_file)
    tasks = [TodoItem(id=1, description="Task 1", completed=False)]
    pm.save(tasks, 2)
    
    assert os.path.exists(temp_file)
    with open(temp_file, 'r') as f:
        data = json.load(f)
    
    assert data["next_id"] == 2
    assert len(data["tasks"]) == 1
    assert data["tasks"][0]["description"] == "Task 1"

def test_load_tasks(temp_file):
    pm = PersistenceManager(temp_file)
    data = {
        "next_id": 5,
        "tasks": [
            {"id": 1, "description": "Loaded Task", "completed": True}
        ]
    }
    with open(temp_file, 'w') as f:
        json.dump(data, f)
    
    tasks, next_id = pm.load()
    assert next_id == 5
    assert len(tasks) == 1
    assert tasks[0].description == "Loaded Task"
    assert tasks[0].completed is True

def test_load_no_file(temp_file):
    pm = PersistenceManager(temp_file)
    # File doesn't exist
    tasks, next_id = pm.load()
    assert tasks == []
    assert next_id == 1

def test_load_corrupted_file(temp_file):
    pm = PersistenceManager(temp_file)
    with open(temp_file, 'w') as f:
        f.write("not json")
    
    tasks, next_id = pm.load()
    assert tasks == []
    assert next_id == 1
