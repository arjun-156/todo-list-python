# To-Do List Application (Console Version)

tasks = []  # store tasks in a list

while True:
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter new task: ")
        tasks.append(task)
        print(f"✅ Task '{task}' added!")

    elif choice == "2":
        if not tasks:
            print("📂 No tasks found.")
        else:
            print("\nYour Tasks:")
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")

    elif choice == "3":
        if not tasks:
            print("⚠️ No tasks to remove.")
        else:
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")
            task_no = int(input("Enter task number to remove: "))
            if 0 < task_no <= len(tasks):
                removed = tasks.pop(task_no - 1)
                print(f"🗑️ Task '{removed}' removed.")
            else:
                print("❌ Invalid task number.")

    elif choice == "4":
        print("👋 Exiting To-Do List. Goodbye!")
        break

    else:
        print("❌ Invalid choice! Please try again.")
