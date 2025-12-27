# Basic Todo List Management

A simple command-line interface (CLI) application to manage tasks in memory.

## Features
- Add tasks with descriptions
- View all tasks with their IDs and status
- Mark tasks as complete by ID
- Update task descriptions by ID
- Delete tasks by ID
- **Automatic Persistence**: Tasks are saved to `tasks.json` and loaded on startup.

## Installation

1. Ensure you have Python 3.x installed.
2. Clone the repository.
3. Install dependencies (optional, only needed for tests):
   ```bash
   pip install pytest
   ```

## Usage

Run the application:
```bash
python src/main.py
```

### Commands
- `add <description>`: Adds a new task.
- `view`: Lists all tasks.
- `complete <id>`: Marks task with `<id>` as complete.
- `update <id> <new description>`: Updates task description.
- `delete <id>`: Deletes the task.
- `help`: Shows available commands.
- `exit` or `quit`: Exits the application.

## Running Tests

Run all tests:
```bash
python -m pytest
```
