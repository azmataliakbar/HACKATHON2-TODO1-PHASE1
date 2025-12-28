# Todo App - Phase 1

A simple console-based todo application built with Python.

## Features

- Add new tasks with titles and descriptions
- List all tasks with their status
- Mark tasks as completed
- Mark tasks as in progress
- Delete tasks
- Interactive command-line interface

## Prerequisites

- Python 3.11.9 or higher
- UV package manager

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies using UV:
   ```bash
   uv sync
   ```

## Usage

Run the application:
```bash
uv run python -m src.main
```

Or if installed as a package:
```bash
todo-app
```

### Commands

- `add` - Add a new task
- `list` - List all tasks
- `complete <id>` - Mark a task as completed
- `in-progress <id>` - Mark a task as in progress
- `delete <id>` - Delete a task
- `quit` or `q` - Exit the application

## Project Structure

```
phase1-todo/
├── src/
│   ├── __init__.py
│   ├── main.py          # Application entry point
│   ├── task_manager.py  # Task management logic
│   ├── models.py        # Data models
│   └── utils.py         # Utility functions
├── tests/
│   └── manual_test_plan.md
├── pyproject.toml       # Project configuration
├── AGENTS.md           # Agent configuration
├── CLAUDE.md           # Claude Code configuration
└── README.md           # This file
```

## Technologies Used

- Python 3.11.9+
- UV package manager
- Claude Code for development assistance
- Spec-Kit Plus for specification-driven development

## Development

To run tests:
```bash
# Manual testing following tests/manual_test_plan.md
```

## License

[Specify your license here]