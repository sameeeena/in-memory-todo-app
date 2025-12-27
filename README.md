# Basic Todo List Management

A simple command-line interface (CLI) application to manage tasks in memory.

## Features
- Add tasks with descriptions, **priorities**, and **due dates**
- View all tasks in a **richly formatted table**
- **Filter** tasks by status or priority
- **Search** tasks by keyword
- Mark tasks as complete by ID
- Update task descriptions, priorities, and due dates by ID
- **Automatic Persistence**: Tasks are saved to `tasks.json` and loaded on startup.

## Installation

1. Ensure you have Python 3.x installed.
2. Clone the repository.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python src/main.py
```

### Commands
- `add <desc> [--priority p] [--due YYYY-MM-DD]`: Adds a new task.
- `view [--status s] [--priority p]`: Lists tasks with optional filters.
- `search <keyword>`: Searches for tasks by description.
- `complete <id>`: Marks task with `<id>` as complete.
- `update <id> [desc] [--priority p] [--due YYYY-MM-DD]`: Updates task.
- `delete <id>`: Deletes the task.
- `help`: Shows available commands.
- `exit` or `quit`: Exits the application.

### Examples
- `add "Fix engine" --priority high --due 2025-12-30`
- `view --priority high`
- `view --status completed`
- `search engine`

## Running Tests

Run all tests:
```bash
python -m pytest
```
