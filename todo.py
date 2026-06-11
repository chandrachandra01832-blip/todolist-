tasks = []
def show_menu():
    print("\n===== TO-DO LIST MENU =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Mark Task as Complete")
    print("5. Exit")
def view_tasks():
    if not tasks:
        print("\nNo tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
def add_task():
    task = input("Enter new task: ")
    tasks.append("[ ] " + task)
    print("Task added successfully!")
def remove_task():
    view_tasks()
    if tasks:
        try:
            task_num = int(input("Enter task number to remove: "))
            if 1 <= task_num <= len(tasks):
                removed = tasks.pop(task_num - 1)
                print(f"Removed: {removed}")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")
def mark_complete():
    view_tasks()
    if tasks:
        try:
            task_num = int(input("Enter task number to mark complete: "))
            if 1 <= task_num <= len(tasks):
                if "[✔]" not in tasks[task_num - 1]:
                    tasks[task_num - 1] = tasks[task_num - 1].replace("[ ]", "[✔]")
                    print("Task marked as complete!")
                else:
                    print("Task is already completed.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")
while True:
    show_menu()
    choice = input("Choose an option (1-5): ")

    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        mark_complete()
    elif choice == "5":
        print("Exiting To-Do List App. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
