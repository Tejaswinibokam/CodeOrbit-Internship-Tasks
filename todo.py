tasks = []
def add_task():
    task = input("Enter your new task: ")
    tasks.append(task)
    print("Task added successfully!")
def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
def remove_task():
    view_tasks()

    if tasks:
        try:
            number = int(input("Enter task number to remove: "))

            if 1 <= number <= len(tasks):
                removed = tasks.pop(number - 1)
                print(f"Task '{removed}' removed successfully!")
            else:
                print("Invalid task number.")

        except ValueError:
            print("Please enter a valid number.")
def main():
    while True:
        print("\n===== TO-DO LIST APP =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice (1-4): "))

            if choice == 1:
                add_task()

            elif choice == 2:
                view_tasks()

            elif choice == 3:
                remove_task()

            elif choice == 4:
                print("Thank you for using To-Do List App!")
                break

            else:
                print("Invalid choice. Please select 1-4.")

        except ValueError:
            print("Please enter a valid number.")
if __name__ == "__main__":
    main()