# To-Do List Application (CLI)

Simple menu-driven to-do list application written in Python. Add tasks, mark them as completed, and view your current list.

## Features
- Add tasks with a short description
- Mark tasks as completed by number
- View all tasks with status labels
- Minimal, dependency-free CLI

## Requirements
- Python 3.8+
- No external libraries required

## Run
```bash
python3 todo_application.py
```

## Usage
When you run the app, you will see a menu:

```
--- To-Do List Menu ---
1. Add Task
2. Mark Task as Completed
3. View Tasks
4. Exit
```

- Choose 1 to add a task (you'll be prompted for a description)
- Choose 2 to mark a task completed (the app shows tasks; enter its number)
- Choose 3 to view all tasks
- Choose 4 to exit

## Example Session
```
--- To-Do List Menu ---
1. Add Task
2. Mark Task as Completed
3. View Tasks
4. Exit
Enter your choice: 1
Enter task description: Buy milk
Task added: Buy milk

--- To-Do List Menu ---
1. Add Task
2. Mark Task as Completed
3. View Tasks
4. Exit
Enter your choice: 3

Your To-Do List:
1. [Incomplete] Buy milk

Enter your choice: 2
1. [Incomplete] Buy milk
Enter task number to mark completed: 1
Task 1 marked as completed.
```

## Project Structure
- `todo_application.py`: Main CLI application

## Notes
- Tasks are stored in memory for the current session only.
