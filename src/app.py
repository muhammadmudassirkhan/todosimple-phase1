import sys
from manager import TaskManager, TaskNotFoundError

def print_menu():
    print("\n--- TODO APP PHASE I ---")
    print("1. Add Task")
    print("2. View Task List")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Toggle Task (Complete/Incomplete)")
    print("6. Exit")

def main():
    manager = TaskManager()

    while True:
        print_menu()
        choice = input("\nSelect an option: ")

        if choice == "1":
            desc = input("Enter task description: ")
            try:
                task = manager.add_task(desc)
                print(f"Added: {task}")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "2":
            tasks = manager.get_all_tasks()
            if not tasks:
                print("Your task list is empty.")
            else:
                print("\nYOUR TASKS:")
                for t in tasks:
                    print(t)

        elif choice == "3":
            try:
                tid = int(input("Enter task ID to update: "))
                new_desc = input("Enter new description: ")
                manager.update_task_description(tid, new_desc)
                print("Task updated successfully.")
            except (ValueError, TaskNotFoundError) as e:
                print(f"Error: {e}")

        elif choice == "5":
            try:
                tid = int(input("Enter task ID to toggle: "))
                manager.toggle_task_status(tid)
                print("Task status toggled.")
            except (ValueError, TaskNotFoundError) as e:
                print(f"Error: {e}")

        elif choice == "4":
            try:
                tid = int(input("Enter task ID to delete: "))
                manager.delete_task(tid)
                print("Task deleted successfully.")
            except (ValueError, TaskNotFoundError) as e:
                print(f"Error: {e}")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
