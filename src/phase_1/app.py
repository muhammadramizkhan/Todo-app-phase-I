import sys
from todo_manager import TodoManager

def print_menu():
    print("\n--- TODO APP (Phase I) ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Completion")
    print("6. Exit")

def get_input(prompt: str) -> str:
    return input(prompt).strip()

def get_int_input(prompt: str) -> int:
    try:
        return int(get_input(prompt))
    except ValueError:
        raise ValueError("Please enter a valid numeric ID")

def main():
    manager = TodoManager()

    while True:
        print_menu()
        choice = get_input("Select an option: ")

        try:
            if choice == "1":
                tasks = manager.view_tasks()
                if not tasks:
                    print("\nNo tasks found.")
                else:
                    print("\n--- YOUR TASKS ---")
                    for task in tasks:
                        status = "✓" if task.is_completed else " "
                        print(f"[{status}] {task.id}: {task.title}")

            elif choice == "2":
                title = get_input("Enter task title: ")
                task = manager.add_task(title)
                print(f"Success: Task added with ID {task.id}")

            elif choice == "3":
                task_id = get_int_input("Enter task ID to update: ")
                new_title = get_input("Enter new task title: ")
                manager.update_task(task_id, new_title)
                print(f"Success: Task {task_id} updated.")

            elif choice == "4":
                task_id = get_int_input("Enter task ID to delete: ")
                manager.delete_task(task_id)
                print(f"Success: Task {task_id} deleted.")

            elif choice == "5":
                task_id = get_int_input("Enter task ID to toggle: ")
                task = manager.toggle_task(task_id)
                status = "Complete" if task.is_completed else "Incomplete"
                print(f"Success: Task {task_id} marked as {status}.")

            elif choice == "6":
                print("Exiting. Data will be lost. Goodbye!")
                sys.exit(0)

            else:
                print("Invalid option. Please choose 1-6.")

        except (ValueError, KeyError) as e:
            print(f"Error: {e}")
        except KeyboardInterrupt:
            print("\nExiting. Goodbye!")
            sys.exit(0)

if __name__ == "__main__":
    main()
