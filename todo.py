
import json
import os
from datetime import datetime

FILE_NAME = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE_NAME):
        print("Warning: tasks.json not found. Starting with an empty list.")
        return []

    try:
        with open(FILE_NAME, "r") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            raise ValueError("Invalid file format")

        for task in tasks:
            if not isinstance(task, dict):
                raise ValueError("Invalid task")

            if not all(key in task for key in
                       ("id", "title", "due_date", "done")):
                raise ValueError("Missing task information")

        return tasks

    except (json.JSONDecodeError, ValueError, OSError):
        print("Warning: tasks.json is damaged. Starting with an empty list.")
        return []


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


def add_task(tasks):
    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty.")
        return

    due_date = input("Enter due date (YYYY-MM-DD) or press Enter: ").strip()

    if due_date:
        try:
            datetime.strptime(due_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date! Use YYYY-MM-DD.")
            return

    new_id = max((task["id"] for task in tasks), default=0) + 1

    task = {
        "id": new_id,
        "title": title,
        "due_date": due_date,
        "done": False
    }

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully! ID:", new_id)


def list_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    sorted_tasks = sorted(
        tasks,
        key=lambda task: (
            task["done"],
            task["due_date"] or "9999-12-31"
        )
    )

    print("\n--- YOUR TASKS ---")

    for task in sorted_tasks:
        status = "Done" if task["done"] else "Pending"
        date = task["due_date"] or "No due date"

        print(
            f'ID: {task["id"]} | '
            f'{task["title"]} | '
            f'Due: {date} | '
            f'Status: {status}'
        )


def mark_done(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print("Task marked as completed!")
            return

    print("Task ID not found.")


def delete_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted successfully!")
            return

    print("Task ID not found.")


def main():
    tasks = load_tasks()

    print("\nWelcome to To-Do Manager!")
    print("Commands: add, list, done <id>, delete <id>, quit")

    while True:
        command = input("\nEnter command: ").strip().lower()

        if command == "add":
            add_task(tasks)

        elif command == "list":
            list_tasks(tasks)

        elif command.startswith("done "):
            try:
                task_id = int(command.split()[1])
                mark_done(tasks, task_id)
            except (ValueError, IndexError):
                print("Use: done <id>")

        elif command.startswith("delete "):
            try:
                task_id = int(command.split()[1])
                delete_task(tasks, task_id)
            except (ValueError, IndexError):
                print("Use: delete <id>")

        elif command == "quit":
            print("Thank you for using To-Do Manager!")
            break

        else:
            print("Invalid command. Try again.")


if __name__ == "__main__":
    main()
