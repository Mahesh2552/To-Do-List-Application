# ---------------------------------
# Class representing a single Task
# ---------------------------------
class Task:
    def __init__(self, description):
        """
        Initialize a new task with a description.
        By default, the task is not completed.
        """
        self.description = description
        self.completed = False

    def mark_completed(self):
        """Mark the task as completed."""
        self.completed = True

    def __str__(self):
        """
        Return a string representation of the task,
        showing Completed if completed or a Incomplete if not.
        """
        status = "Completed" if self.completed else "Incomplete"
        return f"[{status}] {self.description}"


# ---------------------------------
# Class representing the To-Do List
# ---------------------------------
class ToDoList:
    def __init__(self):
        """Initialize an empty list of tasks."""
        self.tasks = []

    def add_task(self, description):
        """
        Create a new Task with the given description
        and add it to the list.
        """
        task = Task(description)
        self.tasks.append(task)
        print(f"Task added: {description}")

    def mark_task_completed(self, index):
        """
        Mark a task as completed by its index in the list.
        Validate the index before updating.
        """
        if 0 <= index < len(self.tasks):
            self.tasks[index].mark_completed()
            print(f"Task {index+1} marked as completed.")
        else:
            print("Invalid task number.")

    def view_tasks(self):
        """
        Display all tasks in the to-do list.
        Shows task number, description, and completion status.
        """
        if not self.tasks:
            print("No tasks found.")
        else:
            print("\nYour To-Do List:")
            for i, task in enumerate(self.tasks, start=1):
                print(f"{i}. {task}")


# Main Function
def main():
    """
    Main function to run the menu-driven To-Do List application.
    Provides options to add tasks, mark them completed, view tasks, or exit.
    """
    obj = ToDoList()

    while True:
        # Display the menu
        print("\n--- To-Do List Menu ---")
        print("1. Add Task")
        print("2. Mark Task as Completed")
        print("3. View Tasks")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            # Add a new task
            desc = input("Enter task description: ")
            obj.add_task(desc)
        elif choice == "2":
            # Mark an existing task as completed
            obj.view_tasks()
            try:
                index = int(input("Enter task number to mark completed: ")) - 1
                obj.mark_task_completed(index)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "3":
            # View all tasks
            obj.view_tasks()
        elif choice == "4":
            # Exit the application
            print("Exiting...")
            break
        else:
            print("Invalid choice, please try again.")


# Starter function
if __name__ == "__main__":
    main()
