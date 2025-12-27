import pytest
from unittest.mock import patch, MagicMock
from todo_app.cli import TodoCLI

def test_cli_add_view():
    cli = TodoCLI()
    
    with patch('builtins.input', side_effect=['add "Buy milk"', 'view', 'exit']):
        with patch('builtins.print') as mock_print:
            with patch.object(cli.console, 'print') as mock_rich_print:
                cli.run()
                
                # Check confirmation message (using regular print)
                calls = [call[0][0] for call in mock_print.call_args_list]
                assert any("Task 'Buy milk' added with ID 1." in s for s in calls)
                
                # Check rich table (mocked console.print)
                table_call = mock_rich_print.call_args_list[0][0][0]
                assert table_call.title == "Todo List"
                assert any(col.header == "Description" for col in table_call.columns)

def test_cli_complete_view():
    cli = TodoCLI()
    
    with patch('builtins.input', side_effect=['add Task', 'complete 1', 'view', 'exit']):
        with patch('builtins.print') as mock_print:
            with patch.object(cli.console, 'print') as mock_rich_print:
                cli.run()
                
                calls = [call[0][0] for call in mock_print.call_args_list]
                assert any("Task ID 1 marked complete." in s for s in calls)
                
                # Rich table check
                table_call = mock_rich_print.call_args_list[0][0][0]
                assert table_call.title == "Todo List"

def test_cli_update_view():
    cli = TodoCLI()
    
    with patch('builtins.input', side_effect=['add Task', 'update 1 "New Task"', 'view', 'exit']):
        with patch('builtins.print') as mock_print:
            with patch.object(cli.console, 'print') as mock_rich_print:
                cli.run()
                
                calls = [call[0][0] for call in mock_print.call_args_list]
                # Updated message matches implementation: "Task ID 1 updated."
                assert any("Task ID 1 updated." in s for s in calls)

def test_cli_delete_view():
    cli = TodoCLI()
    
    with patch('builtins.input', side_effect=['add Task', 'delete 1', 'view', 'exit']):
        with patch('builtins.print') as mock_print:
            cli.run()
            
            calls = [call[0][0] for call in mock_print.call_args_list]
            assert any("Task ID 1 deleted." in s for s in calls)
            assert any("No tasks found." in s for s in calls)