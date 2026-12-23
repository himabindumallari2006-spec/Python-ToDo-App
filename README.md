# To-Do Manager with File Storage

## About the Project

To-Do Manager is a Python command-line application
that helps users manage their daily tasks.

It stores tasks permanently in a JSON file,
so tasks remain available after closing the program.

## Features

- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- Optional due dates
- Date validation (YYYY-MM-DD)
- Automatic JSON file storage
- Pending tasks displayed first
- Handles missing or damaged JSON files

## Technologies Used

- Python
- JSON

## Files

- todo.py - Main Python program
- tasks.json - Stores task information
- README.md - Project documentation

## Commands

| Command     | Description              |
| ----------- | ------------------------ |
| add         | Add a new task           |
| list        | Display all tasks        |
| done <id>   | Mark a task as completed |
| delete <id> | Delete a task            |
| quit        | Exit the program         |

## How to Run

1. Install Python.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run:

   python todo.py

## Sample Task Format

Each task contains:

- id
- title
- due_date
- done

## Storage

All tasks are stored in tasks.json.
Changes are automatically saved after every operation.

## Author

Python Programming Project
