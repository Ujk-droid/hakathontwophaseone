import pytest
from src.models.task import Task
from src.managers.task_manager import TaskManager


class TestViewTasks:
    """Tests for the view tasks functionality."""
    
    def test_get_all_tasks_empty(self):
        """Test getting all tasks when the list is empty."""
        task_manager = TaskManager()
        
        tasks = task_manager.get_all_tasks()
        
        assert tasks == []
        assert len(tasks) == 0
    
    def test_get_all_tasks_with_tasks(self):
        """Test getting all tasks when there are tasks in the manager."""
        task_manager = TaskManager()
        
        task_manager.add_task("First task", "Description 1")
        task_manager.add_task("Second task", "Description 2")
        task_manager.add_task("Third task")
        
        tasks = task_manager.get_all_tasks()
        
        assert len(tasks) == 3
        assert tasks[0].title == "First task"
        assert tasks[1].title == "Second task"
        assert tasks[2].title == "Third task"
        assert tasks[0].description == "Description 1"
        assert tasks[1].description == "Description 2"
        assert tasks[2].description is None
    
    def test_get_task_by_id_found(self):
        """Test getting a task by ID when it exists."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Test task", "Description")
        task_id = task.id
        
        retrieved_task = task_manager.get_task_by_id(task_id)
        
        assert retrieved_task is not None
        assert retrieved_task.id == task_id
        assert retrieved_task.title == "Test task"
        assert retrieved_task.description == "Description"
    
    def test_get_task_by_id_not_found(self):
        """Test getting a task by ID when it doesn't exist."""
        task_manager = TaskManager()
        
        task_manager.add_task("Test task")
        
        retrieved_task = task_manager.get_task_by_id(999)
        
        assert retrieved_task is None
    
    def test_get_tasks_by_status_empty(self):
        """Test getting tasks by status when no tasks match."""
        task_manager = TaskManager()
        
        tasks = task_manager.get_tasks_by_status("done")
        
        assert tasks == []
        assert len(tasks) == 0
    
    def test_get_tasks_by_status_with_matches(self):
        """Test getting tasks by status when there are matches."""
        task_manager = TaskManager()
        
        # Add tasks with different statuses
        task1 = task_manager.add_task("Todo task")
        task2 = task_manager.add_task("In progress task")
        task3 = task_manager.add_task("Done task")
        
        # Manually change statuses for testing
        task2.status = "in_progress"
        task3.status = "done"
        
        # Get tasks by status
        todo_tasks = task_manager.get_tasks_by_status("todo")
        in_progress_tasks = task_manager.get_tasks_by_status("in_progress")
        done_tasks = task_manager.get_tasks_by_status("done")
        
        assert len(todo_tasks) == 1
        assert todo_tasks[0].id == task1.id
        
        assert len(in_progress_tasks) == 1
        assert in_progress_tasks[0].id == task2.id
        
        assert len(done_tasks) == 1
        assert done_tasks[0].id == task3.id
    
    def test_get_tasks_by_invalid_status_error(self):
        """Test that getting tasks by an invalid status raises an error."""
        task_manager = TaskManager()
        
        with pytest.raises(ValueError, match="Status must be one of: 'todo', 'in_progress', 'done'"):
            task_manager.get_tasks_by_status("invalid_status")