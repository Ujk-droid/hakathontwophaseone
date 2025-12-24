"""
Configuration settings for the todo application.
"""

# Default file path for task storage
DEFAULT_STORAGE_PATH = "tasks.json"

# Maximum length for task titles
MAX_TITLE_LENGTH = 200

# Maximum length for task descriptions
MAX_DESCRIPTION_LENGTH = 1000

# Valid task statuses
VALID_STATUSES = ["todo", "in_progress", "done"]

# Default status for new tasks
DEFAULT_TASK_STATUS = "todo"