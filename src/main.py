from todo_app.cli import TodoCLI
from todo_app.core import TodoList
from todo_app.persistence import PersistenceManager

def main():
    pm = PersistenceManager()
    tasks, next_id = pm.load()
    todo_list = TodoList(initial_tasks=tasks, start_id=next_id)
    cli = TodoCLI(todo_list=todo_list)
    cli.run()

if __name__ == "__main__":
    main()
