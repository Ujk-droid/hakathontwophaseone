# Python Console Todo App - Development Guide

## Project Setup

```bash
# Install uv if not already installed
pip install uv

# Initialize the project with Python 3.13+
uv venv --python 3.13

# Activate the virtual environment
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
uv pip install -e .
```

## Build Commands

```bash
# Install the project in development mode
uv pip install -e .

# Run the application
PYTHONPATH=. python -m src.main

# Or run with uv
PYTHONPATH=. uv run python -m src.main
```

## Test Commands

```bash
# Run all tests
uv run pytest

# Run tests with coverage
uv run pytest --cov=src

# Run specific test file
uv run pytest tests/test_add_task.py

# Run linting
uv run ruff check src/
uv run ruff format src/
```

## Development Commands

```bash
# Format code
uv run ruff format src/

# Lint code
uv run ruff check src/

# Run the application in development mode
uv run python -m src.main

# Alternative run command with PYTHONPATH
PYTHONPATH=. uv run python src/main.py
```

## Project Structure

```
src/
├── __init__.py
├── main.py              # Application entry point
├── models/
│   ├── __init__.py
│   └── task.py          # Task data model
├── managers/
│   ├── __init__.py
│   └── task_manager.py  # Task management logic
├── storage/
│   ├── __init__.py
│   └── json_storage.py  # JSON file storage
├── cli/
│   ├── __init__.py
│   └── commands.py      # CLI command handlers
└── config.py            # Configuration settings

tests/
├── __init__.py
├── test_add_task.py
├── test_view_tasks.py
├── test_delete_tasks.py
├── test_update_tasks.py
└── test_mark_complete.py

pyproject.toml            # Project dependencies and configuration
```