# Python Console Todo App - User Guide

## Overview

The Python Console Todo App is a command-line application that helps you manage your personal to-do items. With this application, you can add, view, update, delete, and mark tasks as complete or incomplete.

## Getting Started

### Prerequisites

- Python 3.13 or higher
- uv package manager

### Installation

1. Install the application:
   ```bash
   pip install uv
   uv pip install -e .
   ```

2. The application will be available as a command-line tool.

## Commands

### Add a Task

Add a new task with a title and optional description:

```bash
python -m src.main add "Buy groceries" --description "Milk, bread, eggs"
```

Or using the short form for description:
```bash
python -m src.main add "Buy groceries" -d "Milk, bread, eggs"
```

### List Tasks

List all tasks:
```bash
python -m src.main list
```

List tasks filtered by status:
```bash
python -m src.main list --status todo
python -m src.main list --status in_progress
python -m src.main list --status done
```

### Update a Task

Update an existing task's title or description:
```bash
python -m src.main update 1 --title "Buy weekly groceries" --description "Milk, bread, eggs, fruits"
```

You can update just the title:
```bash
python -m src.main update 1 --title "Buy weekly groceries"
```

Or just the description:
```bash
python -m src.main update 1 -d "Milk, bread, eggs, fruits"
```

### Delete a Task

Delete a task by its ID:
```bash
python -m src.main delete 1
```

### Mark Task as Complete

Mark a task as complete:
```bash
python -m src.main complete 1
```

### Mark Task as Incomplete

Mark a completed task as incomplete:
```bash
python -m src.main incomplete 1
```

### Get Help

Get general help:
```bash
python -m src.main --help
```

Get help for a specific command:
```bash
python -m src.main add --help
python -m src.main list --help
python -m src.main update --help
```

## Task Statuses

Tasks can have one of three statuses:

- `todo`: The task needs to be done (default status)
- `in_progress`: The task is currently being worked on
- `done`: The task has been completed

## Storage

Tasks are stored in a JSON file named `tasks.json` in the current working directory. The file is automatically created when you add your first task.

## Examples

### Basic Workflow

1. Add a task:
   ```bash
   python -m src.main add "Write report" -d "Complete the quarterly report"
   ```

2. View all tasks:
   ```bash
   python -m src.main list
   ```

3. Mark the task as complete:
   ```bash
   python -m src.main complete 1
   ```

4. View only completed tasks:
   ```bash
   python -m src.main list --status done
   ```

### Managing Multiple Tasks

1. Add several tasks:
   ```bash
   python -m src.main add "Buy groceries" -d "Milk, bread, eggs"
   python -m src.main add "Call dentist" -d "Schedule appointment"
   python -m src.main add "Read book" -d "Finish chapter 5"
   ```

2. View all tasks:
   ```bash
   python -m src.main list
   ```

3. Update a task:
   ```bash
   python -m src.main update 2 --title "Call dentist and schedule appointment"
   ```

4. Delete a task you no longer need:
   ```bash
   python -m src.main delete 3
   ```

## Error Handling

The application provides clear error messages when something goes wrong:

- **Invalid command**: Shows help text when an unknown command is entered
- **Missing required fields**: Displays specific error when required fields are not provided
- **Task not found**: Informs you when trying to update, delete, or mark complete/incomplete a task that doesn't exist
- **Invalid status**: Shows error when filtering by an invalid status

## Tips

1. Use descriptive titles for your tasks to easily identify them later
2. Add detailed descriptions for complex tasks
3. Regularly mark completed tasks to keep your list manageable
4. Use the status filter to focus on specific types of tasks