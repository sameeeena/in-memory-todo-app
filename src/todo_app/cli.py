import sys
import shlex
from typing import Optional, List, Dict, Tuple
from datetime import date
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from .core import TodoList, TaskNotFoundError, Priority, TodoItem

class TodoCLI:
    def __init__(self, todo_list: Optional[TodoList] = None):
        self.todo_list = todo_list or TodoList()
        from .persistence import PersistenceManager
        self.persistence_manager = PersistenceManager()
        self.console = Console()

    def _print_feedback(self, message: str, title: str = "Success", style: str = "green"):
        self.console.print(Panel(
            message,
            title=title,
            expand=False,
            border_style=style,
            box=box.ASCII2
        ))

    def _print_error(self, message: str):
        self.console.print(Panel(
            f"[bold red]Error[/]\n{message}",
            title="Error",
            expand=False,
            border_style="red",
            box=box.ASCII2
        ))

    def _save(self):
        self.persistence_manager.save(
            self.todo_list.get_tasks(),
            self.todo_list._next_id
        )

    def _render_table(self, tasks: List[TodoItem], title: str = "Tasks"):
        if not tasks:
            print("No tasks found.")
            return

        table = Table(title=f"[bold magenta]{title}[/]", box=box.ASCII2, border_style="yellow")
        table.add_column("ID", justify="right", style="cyan", no_wrap=True)
        table.add_column("Status", justify="center")
        table.add_column("Priority", justify="center")
        table.add_column("Due Date", justify="center", style="magenta")
        table.add_column("Description", style="green")

        priority_colors = {
            "high": "bold red",
            "medium": "yellow",
            "low": "blue"
        }

        for task in tasks:
            status = "[bold green]✔[/]" if task.completed else "[bold red]✘[/]"
            p_color = priority_colors.get(task.priority.lower(), "white")
            # Explicitly cast priority to upper case for the display string
            display_priority = str(task.priority).upper()
            priority_str = f"[{p_color}]{display_priority}[/]"
            
            # Ensure due date is visible, show "NONE" if empty
            due_str = str(task.due_date) if task.due_date else "[grey50]NONE[/]"
            
            table.add_row(
                str(task.id),
                status,
                priority_str,
                due_str,
                task.description
            )

        self.console.print(table)

    def _parse_flags(self, args: List[str]) -> Tuple[List[str], Dict[str, str]]:
        """Separates positional arguments from --flags."""
        positional = []
        flags = {}
        i = 0
        while i < len(args):
            arg = args[i]
            if arg.startswith("--"):
                if "=" in arg:
                    flag_name, value = arg[2:].split("=", 1)
                    flags[flag_name] = value.strip()
                    i += 1
                else:
                    flag_name = arg[2:]
                    if i + 1 < len(args) and not args[i+1].startswith("--"):
                        flags[flag_name] = args[i+1].strip()
                        i += 2
                    else:
                        flags[flag_name] = True
                        i += 1
            else:
                positional.append(arg)
                i += 1
        return positional, flags

    def run(self):
        print("Todo App CLI - Type 'help' for commands.")
        self.console.print(Panel(
            "[bold magenta]Welcome to your Todo App![/]",
            title="Welcome",
            box=box.ASCII2,
            border_style="magenta",
            expand=False
        ))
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
                    self.handle_view(args)
                elif command == "complete":
                    self.handle_complete(args)
                elif command == "update":
                    self.handle_update(args)
                elif command == "delete":
                    self.handle_delete(args)
                elif command == "search":
                    self.handle_search(args)
                else:
                    print(f"Unknown command: {command}")
            except EOFError:
                break
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

    def show_help(self):
        table = Table(title="[bold magenta]Available Commands[/]", box=box.ASCII2, border_style="yellow")
        table.add_column("Command", style="cyan", no_wrap=True)
        table.add_column("Description", style="green")

        table.add_row("add <desc> [--priority p] [--due date]", "Add a new task")
        table.add_row("view [--status s] [--priority p]", "View tasks (optionally filtered)")
        table.add_row("search <keyword>", "Search tasks by description")
        table.add_row("complete <id>", "Mark a task as complete")
        table.add_row("update <id> [desc] ...", "Update task fields")
        table.add_row("delete <id>", "Delete a task")
        table.add_row("exit / quit", "Exit the application")

        self.console.print(table)

    def handle_add(self, args):
        pos_args, flags = self._parse_flags(args)
        if not pos_args:
            print("Usage: add <description> [--priority high|medium|low] [--due YYYY-MM-DD]")
            return
        
        description = " ".join(pos_args)
        
        # Explicitly check flags for priority
        raw_priority = flags.get("priority")
        priority = Priority.from_str(raw_priority) if raw_priority is not None else Priority.MEDIUM
        
        due_date = None
        if "due" in flags:
            try:
                due_date = date.fromisoformat(str(flags["due"]))
            except ValueError:
                print(f"Warning: Invalid date format '{flags['due']}'. Use YYYY-MM-DD.")

        task = self.todo_list.add_task(description, priority=priority, due_date=due_date)
        self._print_feedback(
            f"Task '[cyan]{task.description}[/]' added with ID [bold cyan]{task.id}[/] (Priority: {task.priority.upper()}, Due: {task.due_date or 'None'}).",
            title="Task Added"
        )
        self._save()

    def handle_view(self, args):
        pos_args, flags = self._parse_flags(args)
        status_filter = None
        if "status" in flags:
            val = str(flags["status"]).lower()
            if val == "completed":
                status_filter = True
            elif val == "incomplete":
                status_filter = False
        
        priority_filter = None
        if "priority" in flags:
            priority_filter = Priority.from_str(str(flags["priority"]))

        tasks = self.todo_list.get_tasks(status=status_filter, priority=priority_filter)
        self._render_table(tasks, title="Todo List")

    def handle_search(self, args):
        if not args:
            print("Usage: search <keyword>")
            return
        keyword = " ".join(args)
        tasks = self.todo_list.search(keyword)
        self._render_table(tasks, title=f"Search Results for '{keyword}'")

    def handle_complete(self, args):
        if not args:
            self._print_error("Usage: complete <id>")
            return
        try:
            task_id = int(args[0])
            task = self.todo_list.mark_complete(task_id)
            self._print_feedback(
                f"Task ID [bold cyan]{task.id}[/] marked complete.",
                title="Task Completed"
            )
            self._save()
        except ValueError:
            self._print_error("Task ID must be an integer.")
        except TaskNotFoundError as e:
            self._print_error(str(e))

    def handle_update(self, args):
        pos_args, flags = self._parse_flags(args)
        if not pos_args:
            print("Usage: update <id> [new description] [--priority p] [--due d]")
            return
        
        try:
            task_id = int(pos_args[0])
            new_description = " ".join(pos_args[1:]) if len(pos_args) > 1 else None
            
            priority = None
            if "priority" in flags:
                priority = Priority.from_str(str(flags["priority"]))
            
            due_date = None
            if "due" in flags:
                try:
                    due_date = date.fromisoformat(str(flags["due"]))
                except ValueError:
                    print(f"Warning: Invalid date format '{flags['due']}'.")

            task = self.todo_list.update_task(
                task_id, 
                new_description=new_description,
                priority=priority,
                due_date=due_date
            )
            self._print_feedback(
                f"Task ID [bold cyan]{task.id}[/] updated (Priority: {task.priority.upper()}, Due: {task.due_date or 'None'}).",
                title="Task Updated"
            )
            self._save()
        except ValueError:
            self._print_error("Task ID must be an integer.")
        except TaskNotFoundError as e:
            self._print_error(str(e))

    def handle_delete(self, args):
        if not args:
            self._print_error("Usage: delete <id>")
            return
        try:
            task_id = int(args[0])
            self.todo_list.delete_task(task_id)
            self._print_feedback(
                f"Task ID [bold cyan]{task_id}[/] deleted.",
                title="Task Deleted",
                style="red"
            )
            self._save()
        except ValueError:
            self._print_error("Task ID must be an integer.")
        except TaskNotFoundError as e:
            self._print_error(str(e))