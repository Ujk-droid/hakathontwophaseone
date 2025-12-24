import sys
import argparse
try:
    from managers.task_manager import TaskManager
    from storage.json_storage import JSONStorage
    from cli.commands import CLICommands
except ImportError:
    # Fallback for when running directly
    from src.managers.task_manager import TaskManager
    from src.storage.json_storage import JSONStorage
    from src.cli.commands import CLICommands


def display_menu():
    """Display the interactive menu."""
    print("\n--- TODO APP MENU ---")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Complete")
    print("6. Mark Task as Incomplete")
    print("7. Exit")


def interactive_mode():
    """Run the application in interactive menu mode."""
    task_manager = TaskManager()
    storage = JSONStorage()

    # Load tasks from storage at startup
    try:
        tasks = storage.load_tasks()
        task_manager._tasks = tasks
        if tasks:
            # Set next ID to be one more than the highest existing ID
            max_id = max(task.id for task in tasks) if tasks else 0
            task_manager._next_id = max_id + 1
    except IOError as e:
        print(f"Warning: Could not load tasks from storage: {e}")
        print("Starting with empty task list.")

    while True:
        display_menu()
        try:
            choice = input("\nChoose an option: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting...")
            break

        if choice == "1":
            # Add Task
            title = input("Enter Task Title: ").strip()
            if not title:
                print("Title cannot be empty!")
                continue
            description = input("Enter Task Description (optional, press Enter to skip): ").strip()
            if not description:
                description = None

            try:
                task = task_manager.add_task(title, description)
                print(f"Task added successfully! ID: {task.id}")
                # Save the updated tasks to storage
                tasks = task_manager.get_all_tasks()
                storage.save_tasks(tasks)
            except ValueError as e:
                print(f"Error adding task: {e}")

        elif choice == "2":
            # View All Tasks
            tasks = task_manager.get_all_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("\nID  | Status      | Title")
                print("-" * 50)
                for task in tasks:
                    status_display = task.status.replace("_", " ").title()
                    print(f"{task.id:<3} | {status_display:<11} | {task.title}")
                    if task.description:
                        print(f"    |             | Description: {task.description}")
                    print()

        elif choice == "3":
            # Update Task
            try:
                task_id = int(input("Enter Task ID to update: "))
            except ValueError:
                print("Invalid task ID. Please enter a number.")
                continue

            # Check if task exists
            existing_task = task_manager.get_task_by_id(task_id)
            if not existing_task:
                print(f"Task with ID {task_id} not found.")
                continue

            print(f"Current title: {existing_task.title}")
            new_title = input("Enter new title (or press Enter to keep current): ").strip()
            if not new_title:
                new_title = existing_task.title

            print(f"Current description: {existing_task.description or 'None'}")
            new_description = input("Enter new description (or press Enter to keep current): ").strip()
            if new_description == "":
                new_description = existing_task.description

            # Use empty string to represent None for description
            if new_description == "":
                new_description = None

            try:
                updated_task = task_manager.update_task(task_id, new_title, new_description)
                if updated_task:
                    print(f"Task {task_id} updated successfully!")
                    # Save the updated tasks to storage
                    tasks = task_manager.get_all_tasks()
                    storage.save_tasks(tasks)
                else:
                    print(f"Task with ID {task_id} not found.")
            except ValueError as e:
                print(f"Error updating task: {e}")

        elif choice == "4":
            # Delete Task
            try:
                task_id = int(input("Enter Task ID to delete: "))
            except ValueError:
                print("Invalid task ID. Please enter a number.")
                continue

            success = task_manager.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted successfully!")
                # Save the updated tasks to storage
                tasks = task_manager.get_all_tasks()
                storage.save_tasks(tasks)
            else:
                print(f"Task with ID {task_id} not found.")

        elif choice == "5":
            # Mark Task as Complete
            try:
                task_id = int(input("Enter Task ID to mark as complete: "))
            except ValueError:
                print("Invalid task ID. Please enter a number.")
                continue

            success = task_manager.mark_task_complete(task_id)
            if success:
                print(f"Task {task_id} marked as complete!")
                # Save the updated tasks to storage
                tasks = task_manager.get_all_tasks()
                storage.save_tasks(tasks)
            else:
                print(f"Task with ID {task_id} not found.")

        elif choice == "6":
            # Mark Task as Incomplete
            try:
                task_id = int(input("Enter Task ID to mark as incomplete: "))
            except ValueError:
                print("Invalid task ID. Please enter a number.")
                continue

            success = task_manager.mark_task_incomplete(task_id)
            if success:
                print(f"Task {task_id} marked as incomplete!")
                # Save the updated tasks to storage
                tasks = task_manager.get_all_tasks()
                storage.save_tasks(tasks)
            else:
                print(f"Task with ID {task_id} not found.")

        elif choice == "7":
            # Exit
            print("Saving and exiting...")
            # Save the tasks before exiting
            tasks = task_manager.get_all_tasks()
            storage.save_tasks(tasks)
            break

        else:
            print("Invalid option. Please choose a number between 1-7.")


def main():
    """
    Main entry point for the todo application.
    """
    parser = argparse.ArgumentParser(add_help=False)  # Disable help to allow interactive mode
    # Check if any arguments were provided
    if len(sys.argv) <= 1:
        # No arguments provided, run interactive mode
        interactive_mode()
    else:
        # Arguments provided, run CLI mode
        task_manager = TaskManager()
        storage = JSONStorage()
        cli = CLICommands(task_manager, storage)

        # Load tasks from storage at startup for CLI mode too
        try:
            tasks = storage.load_tasks()
            task_manager._tasks = tasks
            if tasks:
                # Set next ID to be one more than the highest existing ID
                max_id = max(task.id for task in tasks) if tasks else 0
                task_manager._next_id = max_id + 1
        except IOError as e:
            print(f"Warning: Could not load tasks from storage: {e}")
            print("Starting with empty task list.")

        # Run the CLI
        cli.run()


if __name__ == "__main__":
    main()