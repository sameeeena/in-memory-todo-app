import pytest
from unittest.mock import patch, MagicMock
from todo_app.cli import TodoCLI

def test_cli_add_view():
    cli = TodoCLI()
    
    with patch('builtins.input', side_effect=['add "Buy milk"', 'view', 'exit']):
        with patch('builtins.print') as mock_print:
            with patch.object(cli.console, 'print') as mock_rich_print:
                cli.run()
                
                # Check confirmation message (using rich print)
                assert mock_rich_print.called

                # Check rich table (mocked console.print)
                # Find the table call
                table_call = None
                for call in mock_rich_print.call_args_list:
                    arg = call[0][0]
                    if hasattr(arg, 'title') and "Todo List" in str(arg.title):
                        table_call = arg
                        break
                
                assert table_call is not None
                assert any(col.header == "Description" for col in table_call.columns)

def test_cli_complete_view():
    cli = TodoCLI()
    
    with patch('builtins.input', side_effect=['add Task', 'complete 1', 'view', 'exit']):
        with patch('builtins.print') as mock_print:
            with patch.object(cli.console, 'print') as mock_rich_print:
                cli.run()
                
                # Check rich print called
                assert mock_rich_print.called
                
                # Rich table check
                table_call = None
                for call in mock_rich_print.call_args_list:
                    arg = call[0][0]
                    if hasattr(arg, 'title') and "Todo List" in str(arg.title):
                        table_call = arg
                        break
                assert table_call is not None

def test_cli_update_view():
    cli = TodoCLI()
    
    with patch('builtins.input', side_effect=['add Task', 'update 1 "New Task"', 'view', 'exit']):
        with patch('builtins.print') as mock_print:
            with patch.object(cli.console, 'print') as mock_rich_print:
                cli.run()
                
                # Check rich print called
                assert mock_rich_print.called

def test_cli_delete_view():
    cli = TodoCLI()
    
    with patch('builtins.input', side_effect=['add Task', 'delete 1', 'view', 'exit']):
        with patch('builtins.print') as mock_print:
            with patch.object(cli.console, 'print') as mock_rich_print:
                cli.run()
                
                # Check deletion confirmation (rich print)
                assert mock_rich_print.called
                
                # Check empty list message (regular print)
                calls = [call[0][0] for call in mock_print.call_args_list]
                assert any("No tasks found." in s for s in calls)