# Python Console Todo App

A command-line application for managing personal to-do items with the core CRUD operations: Add, Delete, Update, View, and Mark Complete.

## Features

- Add tasks with titles and optional descriptions
- View all tasks or filter by status
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
- Persistent storage using JSON files

## Prerequisites

- Python 3.13 or higher
- uv package manager

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd todo-app
   ```

2. Install uv if you don't have it:
   ```bash
   pip install uv
   ```

3. Create a virtual environment and install dependencies:
   ```bash
   uv venv --python 3.13
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   uv pip install -e .
   ```

## Usage

### Add a Task
```bash
python -m src.main add "Buy groceries" --description "Milk, bread, eggs"
```

### List All Tasks
```bash
python -m src.main list
```

### List Tasks by Status
```bash
python -m src.main list --status todo
python -m src.main list --status in_progress
python -m src.main list --status done
```

### Update a Task
```bash
python -m src.main update 1 --title "Buy weekly groceries" --description "Milk, bread, eggs, fruits"
```

### Delete a Task
```bash
python -m src.main delete 1
```

### Mark a Task as Complete
```bash
python -m src.main complete 1
```

### Mark a Task as Incomplete
```bash
python -m src.main incomplete 1
```

### Get Help
```bash
python -m src.main --help
python -m src.main add --help
python -m src.main list --help
```

## Project Structure

```
src/
├── main.py              # Application entry point
├── models/
│   └── task.py          # Task data model
├── managers/
│   └── task_manager.py  # Task management logic
├── storage/
│   └── json_storage.py  # JSON file storage
├── cli/
│   └── commands.py      # CLI command handlers
└── config.py            # Configuration settings

tests/
├── test_add_task.py
├── test_view_tasks.py
├── test_delete_tasks.py
├── test_update_tasks.py
└── test_mark_complete.py
```

## Running Tests

```bash
# Run all tests
uv run pytest

# Run specific test file
uv run pytest tests/test_add_task.py

# Run tests with coverage
uv run pytest --cov=src
```

## License

MIT