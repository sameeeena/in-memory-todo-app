import sys
import shlex
from typing import Optional, List
from .core import TodoList, TaskNotFoundError
from .persistence import PersistenceManager

class TodoCLI:
    def __init__(self, todo_list: Optional[TodoList] = None):
        self.todo_list = todo_list or TodoList()
        self.persistence_manager = PersistenceManager()

    def _save(self):
        self.persistence_manager.save(
            self.todo_list.get_tasks(),
            self.todo_list._next_id
        )

    def run(self):
        print("Todo App CLI - Type 'help' for commands.")
        while True:
            try:
                line = input("> ").strip()
                if not line:
                    continue
                
                try:
                    parts = shlex.split(line)
                except ValueError as e:
                    print(f"Error parsing command: {e}")
                    continue

                if not parts:
                    continue

                command = parts[0].lower()
                args = parts[1:]

                if command == "exit" or command == "quit":
                    break
                elif command == "help":
                    self.show_help()
                elif command == "add":
                    self.handle_add(args)
                elif command == "view":
                    self.handle_view()
                elif command == "complete":
                    self.handle_complete(args)
                elif command == "update":
                    self.handle_update(args)
                elif command == "delete":
                    self.handle_delete(args)
                else:
                    print(f"Unknown command: {command}")
            except EOFError:
                break
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

    def show_help(self):
        print("Available commands:")
        print("  add <description>       - Add a new task")
        print("  view                    - View all tasks")
        print("  complete <id>           - Mark a task as complete")
        print("  update <id> <desc>      - Update task description")
        print("  delete <id>             - Delete a task")
        print("  exit / quit             - Exit the application")

    def handle_add(self, args):
        if not args:
            print("Usage: add <description>")
            return
        description = " ".join(args)
        task = self.todo_list.add_task(description)
        print(f"Task '{task.description}' added with ID {task.id}.")
        self._save()

    def handle_view(self):
        tasks = self.todo_list.get_tasks()
        if not tasks:
            print("No tasks found.")
            return
        for task in tasks:
            status = "[X]" if task.completed else "[ ]"
            print(f"{task.id}. {status} {task.description}")

    def handle_complete(self, args):
        if not args:
            print("Usage: complete <id>")
            return
        try:
            task_id = int(args[0])
            task = self.todo_list.mark_complete(task_id)
            print(f"Task ID {task.id} marked complete.")
            self._save()
        except ValueError:
            print("Error: Task ID must be an integer.")
        except TaskNotFoundError as e:
            print(f"Error: {e}")

    def handle_update(self, args):
        if len(args) < 2:
            print("Usage: update <id> <new description>")
            return
        try:
            task_id = int(args[0])
            new_description = " ".join(args[1:])
            task = self.todo_list.update_task(task_id, new_description)
            print(f"Task ID {task.id} updated to '{task.description}'.")
            self._save()
        except ValueError:
            print("Error: Task ID must be an integer.")
        except TaskNotFoundError as e:
            print(f"Error: {e}")

    def handle_delete(self, args):
        if not args:
            print("Usage: delete <id>")
            return
        try:
            task_id = int(args[0])
            self.todo_list.delete_task(task_id)
            print(f"Task ID {task_id} deleted.")
            self._save()
        except ValueError:
            print("Error: Task ID must be an integer.")
        except TaskNotFoundError as e:
            print(f"Error: {e}")
