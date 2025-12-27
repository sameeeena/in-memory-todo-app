import os
import json
import pytest
from unittest.mock import patch
from todo_app.cli import TodoCLI
from todo_app.core import TodoList
from todo_app.persistence import PersistenceManager

@pytest.fixture
def temp_tasks_file(tmp_path):
    return str(tmp_path / "tasks.json")

def test_full_persistence_flow(temp_tasks_file):
    # 1. Start with fresh state
    pm = PersistenceManager(temp_tasks_file)
    todo_list = TodoList()
    cli = TodoCLI(todo_list=todo_list)
    cli.persistence_manager = pm # Override for test
    
    # 2. Add a task via CLI
    with patch('builtins.input', side_effect=['add "Test Task"', 'exit']):
        with patch('builtins.print'):
            cli.run()
    
    # 3. Verify file exists and has data
    assert os.path.exists(temp_tasks_file)
    with open(temp_tasks_file, 'r') as f:
        data = json.load(f)
    assert data["tasks"][0]["description"] == "Test Task"
    
    # 4. Load from file into new instance
    tasks_loaded, next_id_loaded = pm.load()
    new_todo_list = TodoList(initial_tasks=tasks_loaded, start_id=next_id_loaded)
    assert len(new_todo_list.get_tasks()) == 1
    assert new_todo_list.get_tasks()[0].description == "Test Task"
