from task_utils import add_task, mark_task_complete, view_pending_tasks, track_progress
from typing import List, Dict, Any

Task = Dict[str, Any]


def main():
    """Main function to run the Task Management System."""
    tasks: List[Task] = []
    
    while True:
        print("\n" + "=" * 40)
        print("Task Management System")
        print("=" * 40)
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        print("=" * 40)
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            # Add Task
            title = input("Enter task title: ").strip()
            description = input("Enter task description: ").strip()
            due_date = input("Enter due date (YYYY-MM-DD): ").strip()
            add_task(tasks, title, description, due_date)
            
        elif choice == "2":
            # Mark Task as Complete
            if not tasks:
                print("No tasks available!")
            else:
                view_pending_tasks(tasks)
                try:
                    index = int(input("Enter task index to mark as complete: "))
                    mark_task_complete(tasks, index)
                except ValueError:
                    print("Invalid input. Please enter a valid number.")
                    
        elif choice == "3":
            # View Pending Tasks
            view_pending_tasks(tasks)
            
        elif choice == "4":
            # View Progress
            progress = track_progress(tasks)
            total_tasks = len(tasks)
            completed_tasks = sum(1 for task in tasks if task["completed"])
            print(f"\nProgress: {completed_tasks}/{total_tasks} tasks completed ({progress:.1f}%)")
            
        elif choice == "5":
            print("Exiting the program...")
            break
            
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
