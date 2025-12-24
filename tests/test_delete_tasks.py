import pytest
from src.models.task import Task
from src.managers.task_manager import TaskManager


class TestDeleteTask:
    """Tests for the delete task functionality."""
    
    def test_delete_task_success(self):
        """Test deleting a task that exists."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Test task", "Description")
        task_id = task.id
        
        # Verify task exists before deletion
        assert task_manager.get_task_by_id(task_id) is not None
        assert len(task_manager.get_all_tasks()) == 1
        
        # Delete the task
        result = task_manager.delete_task(task_id)
        
        # Verify the task was deleted
        assert result is True
        assert task_manager.get_task_by_id(task_id) is None
        assert len(task_manager.get_all_tasks()) == 0
    
    def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist."""
        task_manager = TaskManager()
        
        # Add a task to ensure the manager isn't empty
        existing_task = task_manager.add_task("Existing task")
        existing_id = existing_task.id
        
        # Try to delete a non-existent task
        result = task_manager.delete_task(999)
        
        # Verify the result and that existing task is still there
        assert result is False
        assert task_manager.get_task_by_id(existing_id) is not None
        assert len(task_manager.get_all_tasks()) == 1
    
    def test_delete_multiple_tasks(self):
        """Test deleting multiple tasks."""
        task_manager = TaskManager()
        
        # Add multiple tasks
        task1 = task_manager.add_task("Task 1")
        task2 = task_manager.add_task("Task 2")
        task3 = task_manager.add_task("Task 3")
        
        # Delete the middle task
        result = task_manager.delete_task(task2.id)
        
        # Verify the result and remaining tasks
        assert result is True
        assert len(task_manager.get_all_tasks()) == 2
        assert task_manager.get_task_by_id(task1.id) is not None
        assert task_manager.get_task_by_id(task2.id) is None
        assert task_manager.get_task_by_id(task3.id) is not None
        
        # Delete another task
        result = task_manager.delete_task(task1.id)
        
        # Verify the result and remaining tasks
        assert result is True
        assert len(task_manager.get_all_tasks()) == 1
        assert task_manager.get_task_by_id(task1.id) is None
        assert task_manager.get_task_by_id(task2.id) is None
        assert task_manager.get_task_by_id(task3.id) is not None
    
    def test_delete_all_tasks(self):
        """Test deleting all tasks."""
        task_manager = TaskManager()
        
        # Add multiple tasks
        task1 = task_manager.add_task("Task 1")
        task2 = task_manager.add_task("Task 2")
        task3 = task_manager.add_task("Task 3")
        
        # Verify all tasks exist
        assert len(task_manager.get_all_tasks()) == 3
        
        # Delete all tasks
        task_manager.delete_task(task1.id)
        task_manager.delete_task(task2.id)
        task_manager.delete_task(task3.id)
        
        # Verify all tasks are deleted
        assert len(task_manager.get_all_tasks()) == 0
        assert task_manager.get_task_by_id(task1.id) is None
        assert task_manager.get_task_by_id(task2.id) is None
        assert task_manager.get_task_by_id(task3.id) is None