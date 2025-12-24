import pytest
from src.models.task import Task
from src.managers.task_manager import TaskManager


class TestAddTask:
    """Tests for the add_task functionality."""
    
    def test_add_task_success(self):
        """Test adding a task with valid parameters."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Test title", "Test description")
        
        assert task.id == 1
        assert task.title == "Test title"
        assert task.description == "Test description"
        assert task.status == "todo"
        assert len(task_manager.get_all_tasks()) == 1
    
    def test_add_task_without_description(self):
        """Test adding a task without a description."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Test title")
        
        assert task.id == 1
        assert task.title == "Test title"
        assert task.description is None
        assert task.status == "todo"
        assert len(task_manager.get_all_tasks()) == 1
    
    def test_add_task_empty_title_error(self):
        """Test that adding a task with an empty title raises an error."""
        task_manager = TaskManager()
        
        with pytest.raises(ValueError, match="Title is required and cannot be empty"):
            task_manager.add_task("")
    
    def test_add_task_whitespace_only_title_error(self):
        """Test that adding a task with whitespace-only title raises an error."""
        task_manager = TaskManager()
        
        with pytest.raises(ValueError, match="Title is required and cannot be empty"):
            task_manager.add_task("   ")
    
    def test_add_task_long_title_error(self):
        """Test that adding a task with a title exceeding 200 characters raises an error."""
        task_manager = TaskManager()
        
        long_title = "A" * 201
        
        with pytest.raises(ValueError, match="Title must be 200 characters or less"):
            task_manager.add_task(long_title)
    
    def test_add_task_long_description_error(self):
        """Test that adding a task with a description exceeding 1000 characters raises an error."""
        task_manager = TaskManager()
        
        long_description = "A" * 1001
        
        with pytest.raises(ValueError, match="Description must be 1000 characters or less"):
            task_manager.add_task("Test title", long_description)
    
    def test_add_multiple_tasks_incremental_ids(self):
        """Test that adding multiple tasks results in incremental IDs."""
        task_manager = TaskManager()
        
        task1 = task_manager.add_task("First task")
        task2 = task_manager.add_task("Second task")
        task3 = task_manager.add_task("Third task")
        
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3
        assert len(task_manager.get_all_tasks()) == 3