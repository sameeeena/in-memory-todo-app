import pytest
from unittest.mock import patch, MagicMock
from todo_app.cli import TodoCLI

def test_cli_add_view():
    cli = TodoCLI()
    
    # Mock inputs for: add task, view, exit
    with patch('builtins.input', side_effect=['add "Buy milk"', 'view', 'exit']):
        with patch('builtins.print') as mock_print:
            cli.run()
            
            # Check if messages were printed
            # Task 'Buy milk' added with ID 1.
            # 1. [ ] Buy milk
            
            calls = [call[0][0] for call in mock_print.call_args_list]
            assert any("Task 'Buy milk' added with ID 1." in s for s in calls)
            assert any("1. [ ] Buy milk" in s for s in calls)

def test_cli_complete_view():
    cli = TodoCLI()
    
    with patch('builtins.input', side_effect=['add Task', 'complete 1', 'view', 'exit']):
        with patch('builtins.print') as mock_print:
            cli.run()
            
            calls = [call[0][0] for call in mock_print.call_args_list]
            assert any("Task ID 1 marked complete." in s for s in calls)
            assert any("1. [X] Task" in s for s in calls)

def test_cli_update_view():
    cli = TodoCLI()
    
    with patch('builtins.input', side_effect=['add Task', 'update 1 "New Task"', 'view', 'exit']):
        with patch('builtins.print') as mock_print:
            cli.run()
            
            calls = [call[0][0] for call in mock_print.call_args_list]
            assert any("Task ID 1 updated to 'New Task'." in s for s in calls)
            assert any("1. [ ] New Task" in s for s in calls)

def test_cli_delete_view():
    cli = TodoCLI()
    
    with patch('builtins.input', side_effect=['add Task', 'delete 1', 'view', 'exit']):
        with patch('builtins.print') as mock_print:
            cli.run()
            
            calls = [call[0][0] for call in mock_print.call_args_list]
            assert any("Task ID 1 deleted." in s for s in calls)
            assert any("No tasks found." in s for s in calls)
