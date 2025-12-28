"""
Main application entry point and user interface.

[Spec]: speckit.plan §2.4 - Main Module
[Task]: T-015 - Implement TodoApp class and main loop
"""

from __future__ import annotations
from typing import Optional

from .task_manager import TaskManager
from .utils import (
    format_task_display,
    get_user_confirmation,
    clear_screen
)


class TodoApp:
    """
    Main application class for the Todo console app.

    [Task]: T-015 - Implement TodoApp class
    """

    def __init__(self) -> None:
        """Initialize the application."""
        self.task_manager = TaskManager()
        self.running = True

    def run(self) -> None:
        """
        Main application loop.

        [Task]: T-016 - Implement main loop
        """
        print("╔════════════════════════════════════╗")
        print("   ===> 📝 TODO APP - PHASE I  <===  ")
        print("╚════════════════════════════════════╝")
        print()

        while self.running:
            self.display_menu()
            choice = input("▶️  Enter your choice (1-6): ").strip()

            try:
                if choice == "1":
                    self.handle_add_task()
                elif choice == "2":
                    self.handle_view_tasks()
                elif choice == "3":
                    self.handle_update_task()
                elif choice == "4":
                    self.handle_delete_task()
                elif choice == "5":
                    self.handle_toggle_status()
                elif choice == "6":
                    print("\n👋 Goodbye! Thanks for using Todo App.")
                    self.running = False
                else:
                    print("❌ Invalid choice. Please enter 1-6.")
            except Exception as e:
                print(f"❌ Error: {e}")

            if self.running:
                input("\nPress Enter to continue...")
                clear_screen()

    def display_menu(self) -> None:
        """
        Display the main menu.
    
        [Task]: T-017 - Implement display_menu
        """
        print("\n🎉 Welcome To Main Menu:\n")
        print("1. 🌟 Add Task Title & Description")
        print("2. 🌟 View Tasks Title & Description")
        print("3. 🌟 Update Task Title & Description")
        print("4. 🗑️  Delete Complete Task")
        print("5. 🎯 Mark ✓ If Task Completed / ☐ If Pending")
        print("6. 👋 Exit")
        print()


    def handle_add_task(self) -> None:
        """
        Handle the Add Task flow.

        [Task]: T-018 - Implement handle_add_task
        [Spec]: speckit.specify §2.1 - Add Task Feature
        """
        print("\n=== Add New Task Title & Description ===")

        # Get title
        title = input("Enter task title: ").strip()

        # Get description (optional)
        description = input("Enter description (press Enter to skip): ").strip()

        try:
            task = self.task_manager.add_task(title, description)
            print(f"\n✓ Task created successfully! [ID: {task.id:08d}]")
            print(f"Title: {task.title}")
        except ValueError as e:
            print(f"\n❌ {e}")

    def handle_view_tasks(self) -> None:
        """
        Handle the View Tasks flow.

        [Task]: T-019 - Implement handle_view_tasks
        [Spec]: speckit.specify §2.2 - View Task List Feature
        """
        print("\n=== Your Tasks ===")

        tasks = self.task_manager.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        for index, task in enumerate(tasks, 1):
            print(format_task_display(task, index))
            if task.description:
                print(f"   Description: {task.description}")

        # Summary
        completed = sum(1 for t in tasks if t.completed)
        pending = len(tasks) - completed
        print(f"\nTotal: {len(tasks)} tasks ({completed} completed, {pending} pending)")

    def handle_update_task(self) -> None:
        """
        Handle the Update Task flow.

        [Task]: T-020 - Implement handle_update_task
        [Spec]: speckit.specify §2.3 - Update Task Feature
        """
        print("\n=== Update Task ===")

        task_id = input("Enter task ID (first 8 chars or full): ").strip()

        # Find task
        task = self.task_manager.get_task_by_partial_id(task_id)
        if task is None:
            print(f"❌ Task not found with ID: {task_id}")
            return

        # Show current values
        print(f"\nCurrent title: {task.title}")
        print(f"Current description: {task.description or '(none)'}")

        # Get new values
        new_title = input("\nNew title (press Enter to keep current): ").strip()
        new_description = input("New description (press Enter to keep current): ").strip()

        try:
            # Only update if user provided new values
            title_to_update = new_title if new_title else None
            desc_to_update = new_description if new_description else None

            if title_to_update is None and desc_to_update is None:
                print("\n⚠️ No changes made.")
                return

            task = self.task_manager.update_task(
                task.id,  # Using task.id instead of task_id string
                title=title_to_update,
                description=desc_to_update
            )

            print("\n✓ Task updated successfully!")
            print(f"Title: {task.title}")
            print(f"Description: {task.description or '(none)'}")
        except ValueError as e:
            print(f"\n❌ {e}")

    def handle_delete_task(self) -> None:
        """
        Handle the Delete Task flow.

        [Task]: T-021 - Implement handle_delete_task
        [Spec]: speckit.specify §2.4 - Delete Task Feature
        """
        print("\n=== Delete Task ===")

        task_id = input("Enter task ID (first 8 chars or full): ").strip()

        # Find task
        task = self.task_manager.get_task_by_partial_id(task_id)
        if task is None:
            print(f"❌ Task not found with ID: {task_id}")
            return

        # Show task details
        print(f"\nTask: {task.title}")
        print(f"Status: {'Completed' if task.completed else 'Pending'}")

        # Confirm deletion
        if get_user_confirmation("\nAre you sure you want to delete this task?"):
            self.task_manager.delete_task(task.id)  # Using task.id instead of task_id string
            print("\n✓ Task deleted successfully!")
        else:
            print("\n⚠️ Deletion cancelled.")

    def handle_toggle_status(self) -> None:
        """
        Handle the Toggle Task Status flow.

        [Task]: T-022 - Implement handle_toggle_status
        [Spec]: speckit.specify §2.5 - Toggle Task Status Feature
        """
        print("\n=== Toggle Task Status ===")

        task_id = input("Enter task ID (first 8 chars or full): ").strip()

        try:
            task = self.task_manager.toggle_task_status(task_id)

            status = "completed" if task.completed else "pending"
            icon = "☑" if task.completed else "☐"

            print(f"\n✓ Task marked as {status}!")
            print(f"Title: {task.title}")
            print(f"Status: {icon} {status.capitalize()}")
        except ValueError as e:
            print(f"\n❌ {e}")


def main() -> None:
    """
    Application entry point.

    [Task]: T-023 - Implement main entry point
    """
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()