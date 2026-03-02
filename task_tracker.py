def display_menu():
    print("\n=== Task Tracker ===")
    print("Commands: add | view | complete | exit")


def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")


def add_task(tasks):
    task = input("Enter new task: ").strip()
    if not task:
        print("Task cannot be empty.")
        return
    tasks.append(f"[ ] {task}")
    print(f"Task '{task}' added.")


def complete_task(tasks):
    if not tasks:
        print("No tasks to complete.")
        return

    view_tasks(tasks)

    index_input = input("Enter task number to complete: ").strip()

    if not index_input.isdigit():
        print("Invalid input. Please enter a number.")
        return

    index = int(index_input)

    if index < 1 or index > len(tasks):
        print("Invalid task number.")
        return

    # Convert to 0-based index
    task_index = index - 1

    if tasks[task_index].startswith("[x]"):
        print("Task is already completed.")
        return

    # Mark as completed (instead of removing)
    task_name = tasks[task_index][4:] if tasks[task_index].startswith("[ ]") else tasks[task_index]
    tasks[task_index] = f"[x] {task_name}"
    print(f"Task '{task_name}' marked as completed.")


def main():
    tasks = []

    while True:
        display_menu()
        command = input("Enter command: ").strip().lower()

        if command == "add":
            add_task(tasks)

        elif command == "view":
            view_tasks(tasks)

        elif command == "complete":
            complete_task(tasks)

        elif command == "exit":
            print("Goodbye!")
            break

        else:
            print("Invalid command. Please use add, view, complete, or exit.")


if __name__ == "__main__":
    main()