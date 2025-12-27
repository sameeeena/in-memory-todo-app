import pytest
from datetime import date
from todo_app.core import TodoList, Priority, TodoItem

def test_task_with_priority():
    todo_list = TodoList()
    task = todo_list.add_task("High priority task", priority=Priority.HIGH)
    assert task.priority == Priority.HIGH
    assert todo_list.get_tasks(priority=Priority.HIGH)[0].description == "High priority task"

def test_task_with_due_date():
    todo_list = TodoList()
    due = date(2025, 12, 31)
    task = todo_list.add_task("Deadline task", due_date=due)
    assert task.due_date == due

def test_search_tasks():
    todo_list = TodoList()
    todo_list.add_task("Apple")
    todo_list.add_task("Banana")
    todo_list.add_task("Pineapple")
    
    results = todo_list.search("apple")
    assert len(results) == 2
    assert any(t.description == "Apple" for t in results)
    assert any(t.description == "Pineapple" for t in results)

def test_filter_by_status():
    todo_list = TodoList()
    todo_list.add_task("Task 1")
    todo_list.add_task("Task 2")
    todo_list.mark_complete(1)
    
    completed = todo_list.get_tasks(status=True)
    assert len(completed) == 1
    assert completed[0].id == 1
    
    incomplete = todo_list.get_tasks(status=False)
    assert len(incomplete) == 1
    assert incomplete[0].id == 2
