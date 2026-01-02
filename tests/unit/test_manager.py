import pytest
from manager import TaskManager, TaskNotFoundError

def test_add_task():
    manager = TaskManager()
    task = manager.add_task("Buy milk")
    assert task.description == "Buy milk"
    assert task.id == 1
    assert task.is_completed == False

def test_add_empty_task():
    manager = TaskManager()
    with pytest.raises(ValueError):
        manager.add_task("")

def test_update_task_description():
    manager = TaskManager()
    manager.add_task("Old")
    manager.update_task_description(1, "New")
    assert manager.get_all_tasks()[0].description == "New"

def test_update_invalid_id():
    manager = TaskManager()
    with pytest.raises(TaskNotFoundError):
        manager.update_task_description(99, "New")

def test_delete_task():
    manager = TaskManager()
    manager.add_task("A")
    manager.delete_task(1)
    assert len(manager.get_all_tasks()) == 0

def test_delete_invalid_id():
    manager = TaskManager()
    with pytest.raises(TaskNotFoundError):
        manager.delete_task(99)
