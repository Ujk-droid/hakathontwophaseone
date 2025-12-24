import pytest
from src.models.task import Task
from src.managers.task_manager import TaskManager


class TestUpdateTask:
    """Tests for the update task functionality."""
    
    def test_update_task_title_success(self):
        """Test updating a task's title."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Original title", "Original description")
        task_id = task.id
        
        # Update the title
        updated_task = task_manager.update_task(task_id, title="New title")
        
        # Verify the update
        assert updated_task is not None
        assert updated_task.id == task_id
        assert updated_task.title == "New title"
        assert updated_task.description == "Original description"
        assert updated_task.status == "todo"
    
    def test_update_task_description_success(self):
        """Test updating a task's description."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Original title", "Original description")
        task_id = task.id
        
        # Update the description
        updated_task = task_manager.update_task(task_id, description="New description")
        
        # Verify the update
        assert updated_task is not None
        assert updated_task.id == task_id
        assert updated_task.title == "Original title"
        assert updated_task.description == "New description"
        assert updated_task.status == "todo"
    
    def test_update_task_both_fields_success(self):
        """Test updating both title and description."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Original title", "Original description")
        task_id = task.id
        
        # Update both title and description
        updated_task = task_manager.update_task(
            task_id, 
            title="New title", 
            description="New description"
        )
        
        # Verify the update
        assert updated_task is not None
        assert updated_task.id == task_id
        assert updated_task.title == "New title"
        assert updated_task.description == "New description"
        assert updated_task.status == "todo"
    
    def test_update_task_partial_fields(self):
        """Test updating only some fields while others remain unchanged."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Original title", "Original description")
        task.status = "in_progress"  # Change status to verify it doesn't change
        task_id = task.id
        
        # Update only the title
        updated_task = task_manager.update_task(task_id, title="New title")
        
        # Verify only the title changed
        assert updated_task is not None
        assert updated_task.id == task_id
        assert updated_task.title == "New title"
        assert updated_task.description == "Original description"
        assert updated_task.status == "in_progress"
    
    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        task_manager = TaskManager()
        
        # Add a task to ensure the manager isn't empty
        existing_task = task_manager.add_task("Existing task")
        existing_id = existing_task.id
        
        # Try to update a non-existent task
        result = task_manager.update_task(999, title="New title")
        
        # Verify the result and that existing task is unchanged
        assert result is None
        existing_task_after = task_manager.get_task_by_id(existing_id)
        assert existing_task_after is not None
        assert existing_task_after.title == "Existing task"
    
    def test_update_task_empty_title_error(self):
        """Test that updating a task with an empty title raises an error."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Original title")
        task_id = task.id
        
        with pytest.raises(ValueError, match="Title is required and cannot be empty"):
            task_manager.update_task(task_id, title="")
    
    def test_update_task_whitespace_only_title_error(self):
        """Test that updating a task with whitespace-only title raises an error."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Original title")
        task_id = task.id
        
        with pytest.raises(ValueError, match="Title is required and cannot be empty"):
            task_manager.update_task(task_id, title="   ")
    
    def test_update_task_long_title_error(self):
        """Test that updating a task with a title exceeding 200 characters raises an error."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Original title")
        task_id = task.id
        
        long_title = "A" * 201
        
        with pytest.raises(ValueError, match="Title must be 200 characters or less"):
            task_manager.update_task(task_id, title=long_title)
    
    def test_update_task_long_description_error(self):
        """Test that updating a task with a description exceeding 1000 characters raises an error."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Original title")
        task_id = task.id
        
        long_description = "A" * 1001
        
        with pytest.raises(ValueError, match="Description must be 1000 characters or less"):
            task_manager.update_task(task_id, description=long_description)
    
    def test_update_task_to_none_description(self):
        """Test updating a task's description to None."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Original title", "Original description")
        task_id = task.id
        
        # Update the description to None
        updated_task = task_manager.update_task(task_id, description=None)
        
        # Verify the update
        assert updated_task is not None
        assert updated_task.id == task_id
        assert updated_task.title == "Original title"
        assert updated_task.description is None
        assert updated_task.status == "todo"