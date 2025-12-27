import pytest
from todo_app.core import TodoList, TaskNotFoundError

def test_add_task():
    todo_list = TodoList()
    task = todo_list.add_task("Test task")
    assert task.id == 1
    assert task.description == "Test task"
    assert task.completed is False
    assert len(todo_list.get_tasks()) == 1

def test_get_tasks():
    todo_list = TodoList()
    todo_list.add_task("Task 1")
    todo_list.add_task("Task 2")
    tasks = todo_list.get_tasks()
    assert len(tasks) == 2
    assert tasks[0].description == "Task 1"
    assert tasks[1].description == "Task 2"

def test_mark_complete():
    todo_list = TodoList()
    task = todo_list.add_task("Test task")
    updated_task = todo_list.mark_complete(task.id)
    assert updated_task.completed is True
    assert todo_list.get_tasks()[0].completed is True

def test_mark_complete_not_found():
    todo_list = TodoList()
    with pytest.raises(TaskNotFoundError):
        todo_list.mark_complete(99)

def test_update_task():
    todo_list = TodoList()
    task = todo_list.add_task("Old description")
    updated_task = todo_list.update_task(task.id, "New description")
    assert updated_task.description == "New description"
    assert todo_list.get_tasks()[0].description == "New description"

def test_update_task_not_found():
    todo_list = TodoList()
    with pytest.raises(TaskNotFoundError):
        todo_list.update_task(99, "New description")

def test_delete_task():
    todo_list = TodoList()
    task = todo_list.add_task("Test task")
    todo_list.delete_task(task.id)
    assert len(todo_list.get_tasks()) == 0

def test_delete_task_not_found():
    todo_list = TodoList()
    with pytest.raises(TaskNotFoundError):
        todo_list.delete_task(99)
