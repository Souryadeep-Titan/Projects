#Task Manager
import os

FILENAME = "tasks.txt"

# Make sure file exists
if not os.path.exists(FILENAME):
    with open(FILENAME, "w") as f:
        pass

def add_task():
    task = input("Enter new task: ")
    with open(FILENAME, "a") as f:
        f.write(task + "\n")
    print("✅ Task added!")

def view_tasks():
    with open(FILENAME, "r") as f:
        tasks = f.readlines()

    if not tasks:
        print("📭 No tasks found.")
        return

    print("\n📋 Your Tasks:")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task.strip()}")
    print()

def delete_task():
    view_tasks()
    try:
        num = int(input("Enter task number to delete: "))
        with open(FILENAME, "r") as f:
            tasks = f.readlines()

        if 0 < num <= len(tasks):
            removed = tasks.pop(num - 1)
            with open(FILENAME, "w") as f:
                f.writelines(tasks)
            print(f"🗑️ Task '{removed.strip()}' deleted!")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

def main():
    while True:
        print("\n==== To-Do List ====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            print("Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice, try again.")

if __name__ == "__main__":
    main()
