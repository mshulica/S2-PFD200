# Study Task Manager

A Python application built to help computing students organise and track their academic tasks, assignments, and personal goals. Available as both a **CLI** (command-line) application and a **GUI** (graphical interface).

**Author:** Dragos Sima | **Student ID:** 125436
**Module:** S2-PFD200 Professional Development
**Institution:** FdSc / Cert HE Computing

---

## Features

- Add tasks with title, description, priority (High / Medium / Low), deadline, and category
- View tasks sorted by **priority** or **deadline**
- Filter **pending-only** tasks
- Mark tasks as **complete**
- Remove tasks by ID
- **Search** tasks by keyword (title or description)
- **Statistics dashboard** with visual progress bar
- Persistent storage via **JSON** — data is saved between sessions

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.x | Core programming language |
| JSON | Data persistence (file-based storage) |
| OOP (Classes) | Task and TaskManager abstractions |
| tkinter | Graphical user interface (GUI mode) |
| datetime module | Timestamps |
| os module | File path handling |

---

## Project Structure

```
study-task-manager/
│
├── task_manager.py       # CLI application (command-line interface)
├── task_manager_gui.py   # GUI application (graphical interface)
├── tasks.json            # Auto-generated data file (created on first run)
└── README.md             # Project documentation
```

> `tasks.json` is shared between both modes — tasks added via CLI are visible in the GUI and vice versa.

---

## How to Run

Make sure you have **Python 3.6+** installed. No external libraries required.

### CLI Mode (command-line)

```bash
python task_manager.py
```

### GUI Mode (graphical interface)

```bash
python task_manager_gui.py
```

---

## Usage Example — CLI

```
==================================================
       STUDY TASK MANAGER — Dragos Sima
==================================================
  1. Add new task
  2. List all tasks (by priority)
  3. List all tasks (by deadline)
  4. List pending tasks only
  5. Mark task as complete
  6. Remove task
  7. Search tasks
  8. Show statistics
  0. Exit
==================================================
```

**Adding a task:**
```
Title: Complete PFD200 Portfolio
Description: Write self-assessment and project proposal
Priority: High
Deadline: 2026-06-12
Category: Computing
→ Task #1 'Complete PFD200 Portfolio' added successfully.
```

**Statistics view:**
```
Total tasks    : 5
Completed      : 3
Pending        : 2
High priority  : 1 pending
Progress       : [██████████████░░░░░░] 60%
```

---

## Class Design

| Class | Responsibility | Key Methods |
|---|---|---|
| `Task` | Represents a single task with all its attributes | `to_dict()`, `from_dict()`, `__str__()` |
| `TaskManager` | Manages the collection of tasks; handles persistence | `add_task()`, `remove_task()`, `complete_task()`, `list_tasks()`, `search_tasks()`, `show_stats()`, `load()`, `save()` |

---

## Skills Demonstrated

- **Object-Oriented Programming** — `Task` and `TaskManager` classes with encapsulation and single-responsibility design
- **File I/O** — Reading and writing JSON for persistent data storage
- **Data Structures** — Lists, dictionaries, sorting with lambda functions
- **Input Validation** — Handling invalid user input gracefully
- **CLI Design** — Clear, user-friendly menu-driven interface
- **GUI Development** — Tkinter-based graphical interface with live filtering and search
- **Version Control** — Project managed with Git, following `feat:`, `fix:`, `docs:` commit conventions

---

## Future Improvements

- Deadline input validation using `datetime.strptime()`
- Export tasks to CSV report
- Cloud sync via a REST API
- Recurring tasks and deadline reminders

---

*Developed as part of FdSc Computing — Professional Development Module (S2-PFD200), 2025/2026*
