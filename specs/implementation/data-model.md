# Data Model Design for Python Console Todo App

## Task Entity

### Fields
- **id**: `int` (auto-generated, unique)
  - Purpose: Unique identifier for each task
  - Constraints: Positive integer, auto-incremented
  - Example: 1, 2, 3

- **title**: `str` (required)
  - Purpose: Brief description of the task
  - Constraints: 1-200 characters, non-empty
  - Example: "Buy groceries", "Finish report"

- **description**: `str` (optional)
  - Purpose: Detailed information about the task
  - Constraints: 0-1000 characters
  - Example: "Milk, bread, eggs, and vegetables"

- **status**: `str` (required)
  - Purpose: Current state of the task
  - Constraints: Must be one of "todo", "in_progress", "done"
  - Example: "todo", "in_progress", "done"

- **created_date**: `str` (ISO format datetime)
  - Purpose: Timestamp when task was created
  - Format: ISO 8601 format (YYYY-MM-DDTHH:MM:SS.ssssss)
  - Example: "2025-12-23T10:30:00.000000"

- **completed_date**: `str` (ISO format datetime, optional)
  - Purpose: Timestamp when task was marked complete
  - Format: ISO 8601 format (YYYY-MM-DDTHH:MM:SS.ssssss) or null
  - Example: "2025-12-23T15:45:00.000000" or null

### Example JSON Representation
```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, bread, eggs, and vegetables",
  "status": "todo",
  "created_date": "2025-12-23T10:30:00.000000",
  "completed_date": null
}
```

## Validation Rules

### Title Validation
- Must be between 1 and 200 characters
- Cannot be empty or contain only whitespace
- Should not contain control characters

### Description Validation
- If provided, must be between 1 and 1000 characters
- Can be omitted (null/empty)

### Status Validation
- Must be exactly one of: "todo", "in_progress", "done"
- Case-sensitive
- Required field

### ID Validation
- Must be a positive integer
- Must be unique within the application
- Auto-generated, not user-provided

### Date Format Validation
- Must follow ISO 8601 format
- created_date is required at task creation
- completed_date is optional, only set when status changes to "done"

## State Transitions

### Status Changes
- "todo" → "in_progress": When user starts working on task
- "in_progress" → "done": When user completes task
- "done" → "todo": When user re-opens completed task
- "todo" → "done": Direct completion without intermediate state
- "in_progress" → "todo": When user decides to postpone task

### Constraints on Transitions
- All state transitions are allowed
- completed_date is set when status becomes "done"
- completed_date is cleared when status changes from "done" to any other state