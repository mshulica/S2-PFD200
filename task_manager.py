"""
Study Task Manager
Author: Dragos Sima | Student ID: 125436
Module: S2-PFD200 Professional Development
"""

import json
import os
from datetime import datetime


class Task:
    def __init__(self, title, description, priority, deadline, category="General"):
        self.id = None
        self.title = title
        self.description = description
        self.priority = priority.capitalize()  # High, Medium, Low
        self.deadline = deadline
        self.category = category
        self.completed = False
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "deadline": self.deadline,
            "category": self.category,
            "completed": self.completed,
            "created_at": self.created_at,
        }

    @staticmethod
    def from_dict(data):
        task = Task(
            data["title"],
            data["description"],
            data["priority"],
            data["deadline"],
            data.get("category", "General"),
        )
        task.id = data["id"]
        task.completed = data["completed"]
        task.created_at = data["created_at"]
        return task

    def __str__(self):
        status = "[DONE]" if self.completed else "[    ]"
        return (
            f"{status} #{self.id} | {self.title} | "
            f"Priority: {self.priority} | Deadline: {self.deadline} | "
            f"Category: {self.category}"
        )


class TaskManager:
    PRIORITY_ORDER = {"High": 1, "Medium": 2, "Low": 3}
    DATA_FILE = "tasks.json"

    def __init__(self):
        self.tasks = []
        self._next_id = 1
        self.load()

    def load(self):
        if os.path.exists(self.DATA_FILE):
            with open(self.DATA_FILE, "r") as f:
                data = json.load(f)
                self.tasks = [Task.from_dict(t) for t in data.get("tasks", [])]
                self._next_id = data.get("next_id", 1)

    def save(self):
        data = {
            "tasks": [t.to_dict() for t in self.tasks],
            "next_id": self._next_id,
        }
        with open(self.DATA_FILE, "w") as f:
            json.dump(data, f, indent=2)

    def add_task(self, title, description, priority, deadline, category="General"):
        if priority.capitalize() not in self.PRIORITY_ORDER:
            print("  Priority must be: High, Medium, or Low.")
            return
        task = Task(title, description, priority, deadline, category)
        task.id = self._next_id
        self._next_id += 1
        self.tasks.append(task)
        self.save()
        print(f"  Task #{task.id} '{title}' added successfully.")

    def remove_task(self, task_id):
        task = self._find(task_id)
        if task:
            self.tasks.remove(task)
            self.save()
            print(f"  Task #{task_id} removed.")
        else:
            print(f"  Task #{task_id} not found.")

    def complete_task(self, task_id):
        task = self._find(task_id)
        if task:
            task.completed = True
            self.save()
            print(f"  Task #{task_id} marked as complete.")
        else:
            print(f"  Task #{task_id} not found.")

    def list_tasks(self, show_completed=True, sort_by="priority"):
        tasks = self.tasks if show_completed else [t for t in self.tasks if not t.completed]
        if sort_by == "priority":
            tasks = sorted(tasks, key=lambda t: self.PRIORITY_ORDER.get(t.priority, 99))
        elif sort_by == "deadline":
            tasks = sorted(tasks, key=lambda t: t.deadline)
        if not tasks:
            print("  No tasks found.")
            return
        print(f"\n  {'─'*70}")
        for task in tasks:
            print(f"  {task}")
        print(f"  {'─'*70}")

    def show_stats(self):
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t.completed)
        pending = total - completed
        high = sum(1 for t in self.tasks if t.priority == "High" and not t.completed)
        print(f"\n  {'─'*40}")
        print(f"  Total tasks    : {total}")
        print(f"  Completed      : {completed}")
        print(f"  Pending        : {pending}")
        print(f"  High priority  : {high} pending")
        if total > 0:
            pct = (completed / total) * 100
            bar = int(pct / 5) * "█" + int((100 - pct) / 5) * "░"
            print(f"  Progress       : [{bar}] {pct:.0f}%")
        print(f"  {'─'*40}")

    def search_tasks(self, keyword):
        results = [t for t in self.tasks if keyword.lower() in t.title.lower()
                   or keyword.lower() in t.description.lower()]
        if results:
            print(f"\n  Found {len(results)} result(s) for '{keyword}':")
            for t in results:
                print(f"  {t}")
        else:
            print(f"  No tasks found matching '{keyword}'.")

    def _find(self, task_id):
        return next((t for t in self.tasks if t.id == task_id), None)


def print_menu():
    print("\n" + "=" * 50)
    print("       STUDY TASK MANAGER — Dragos Sima")
    print("=" * 50)
    print("  1. Add new task")
    print("  2. List all tasks (by priority)")
    print("  3. List all tasks (by deadline)")
    print("  4. List pending tasks only")
    print("  5. Mark task as complete")
    print("  6. Remove task")
    print("  7. Search tasks")
    print("  8. Show statistics")
    print("  0. Exit")
    print("=" * 50)


def get_input(prompt, default=None):
    value = input(prompt).strip()
    return value if value else default


def main():
    manager = TaskManager()
    print("\n  Welcome to Study Task Manager!")
    print("  Your academic tasks, organised.")

    while True:
        print_menu()
        choice = get_input("  Choose an option: ", "")

        if choice == "1":
            print("\n  --- Add New Task ---")
            title = get_input("  Title: ")
            desc = get_input("  Description: ")
            priority = get_input("  Priority (High/Medium/Low): ", "Medium")
            deadline = get_input("  Deadline (YYYY-MM-DD): ", "2026-06-12")
            category = get_input("  Category (e.g. Computing, Maths): ", "General")
            if title:
                manager.add_task(title, desc, priority, deadline, category)

        elif choice == "2":
            print("\n  --- All Tasks (by Priority) ---")
            manager.list_tasks(sort_by="priority")

        elif choice == "3":
            print("\n  --- All Tasks (by Deadline) ---")
            manager.list_tasks(sort_by="deadline")

        elif choice == "4":
            print("\n  --- Pending Tasks ---")
            manager.list_tasks(show_completed=False, sort_by="priority")

        elif choice == "5":
            task_id = get_input("  Task ID to complete: ")
            if task_id and task_id.isdigit():
                manager.complete_task(int(task_id))

        elif choice == "6":
            task_id = get_input("  Task ID to remove: ")
            if task_id and task_id.isdigit():
                manager.remove_task(int(task_id))

        elif choice == "7":
            keyword = get_input("  Search keyword: ")
            if keyword:
                manager.search_tasks(keyword)

        elif choice == "8":
            manager.show_stats()

        elif choice == "0":
            print("\n  Goodbye! Keep up the good work!\n")
            break

        else:
            print("  Invalid option. Please try again.")


if __name__ == "__main__":
    main()
