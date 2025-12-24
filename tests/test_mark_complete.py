import pytest
from src.models.task import Task
from src.managers.task_manager import TaskManager


class TestMarkComplete:
    """Tests for the mark complete/incomplete functionality."""
    
    def test_mark_task_complete_success(self):
        """Test marking a task as complete."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Test task", "Description")
        task_id = task.id
        
        # Verify initial state
        assert task.status == "todo"
        assert task.completed_date is None
        
        # Mark as complete
        result = task_manager.mark_task_complete(task_id)
        
        # Verify the update
        assert result is True
        updated_task = task_manager.get_task_by_id(task_id)
        assert updated_task.status == "done"
        assert updated_task.completed_date is not None
    
    def test_mark_task_incomplete_success(self):
        """Test marking a completed task as incomplete."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Test task", "Description")
        task_id = task.id
        
        # First mark as complete
        task_manager.mark_task_complete(task_id)
        task_after_complete = task_manager.get_task_by_id(task_id)
        assert task_after_complete.status == "done"
        assert task_after_complete.completed_date is not None
        
        # Then mark as incomplete
        result = task_manager.mark_task_incomplete(task_id)
        
        # Verify the update
        assert result is True
        updated_task = task_manager.get_task_by_id(task_id)
        assert updated_task.status == "todo"
        assert updated_task.completed_date is None
    
    def test_mark_task_complete_not_found(self):
        """Test marking a task as complete when it doesn't exist."""
        task_manager = TaskManager()
        
        # Add a task to ensure the manager isn't empty
        existing_task = task_manager.add_task("Existing task")
        existing_id = existing_task.id
        
        # Try to mark a non-existent task as complete
        result = task_manager.mark_task_complete(999)
        
        # Verify the result and that existing task is unchanged
        assert result is False
        existing_task_after = task_manager.get_task_by_id(existing_id)
        assert existing_task_after is not None
        assert existing_task_after.status == "todo"
    
    def test_mark_task_incomplete_not_found(self):
        """Test marking a task as incomplete when it doesn't exist."""
        task_manager = TaskManager()
        
        # Add a task to ensure the manager isn't empty
        existing_task = task_manager.add_task("Existing task")
        existing_id = existing_task.id
        
        # Try to mark a non-existent task as incomplete
        result = task_manager.mark_task_incomplete(999)
        
        # Verify the result and that existing task is unchanged
        assert result is False
        existing_task_after = task_manager.get_task_by_id(existing_id)
        assert existing_task_after is not None
        assert existing_task_after.status == "todo"
    
    def test_mark_task_incomplete_when_already_todo(self):
        """Test marking a 'todo' task as incomplete (should remain 'todo')."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Test task")
        task_id = task.id
        
        # Verify initial state
        assert task.status == "todo"
        
        # Mark as incomplete (though it's already 'todo')
        result = task_manager.mark_task_incomplete(task_id)
        
        # Verify it remains 'todo'
        assert result is True
        updated_task = task_manager.get_task_by_id(task_id)
        assert updated_task.status == "todo"
        assert updated_task.completed_date is None
    
    def test_mark_task_complete_from_in_progress(self):
        """Test marking an 'in_progress' task as complete."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Test task")
        task_id = task.id
        
        # Change status to 'in_progress'
        task.status = "in_progress"
        
        # Mark as complete
        result = task_manager.mark_task_complete(task_id)
        
        # Verify the transition
        assert result is True
        updated_task = task_manager.get_task_by_id(task_id)
        assert updated_task.status == "done"
        assert updated_task.completed_date is not None
    
    def test_mark_task_incomplete_from_in_progress(self):
        """Test marking an 'in_progress' task as incomplete."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Test task")
        task_id = task.id
        
        # Change status to 'in_progress'
        task.status = "in_progress"
        
        # Mark as incomplete
        result = task_manager.mark_task_incomplete(task_id)
        
        # Verify the transition
        assert result is True
        updated_task = task_manager.get_task_by_id(task_id)
        assert updated_task.status == "todo"
        assert updated_task.completed_date is None
    
    def test_mark_task_complete_preserves_other_attributes(self):
        """Test that marking a task as complete preserves other attributes."""
        task_manager = TaskManager()
        
        task = task_manager.add_task("Original title", "Original description")
        task_id = task.id
        
        # Mark as complete
        task_manager.mark_task_complete(task_id)
        
        # Verify that other attributes are preserved
        updated_task = task_manager.get_task_by_id(task_id)
        assert updated_task.id == task_id
        assert updated_task.title == "Original title"
        assert updated_task.description == "Original description"
        assert updated_task.status == "done"
        assert updated_task.completed_date is not None