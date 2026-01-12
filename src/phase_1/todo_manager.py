from dataclasses import dataclass
from typing import Dict, List, Optional

@dataclass
class Task:
    """Represents a single todo item."""
    id: int
    title: str
    is_completed: bool = False

class TodoManager:
    """In-memory task manager for Phase I."""

    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str) -> Task:
        """Adds a new task to the collection."""
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        task = Task(id=self._next_id, title=title.strip())
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def view_tasks(self) -> List[Task]:
        """Returns all tasks in the collection."""
        return list(self._tasks.values())

    def update_task(self, task_id: int, new_title: str) -> Task:
        """Updates an existing task's title."""
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")

        if not new_title.strip():
            raise ValueError("Task title cannot be empty")

        task = self._tasks[task_id]
        task.title = new_title.strip()
        return task

    def delete_task(self, task_id: int) -> None:
        """Deletes a task from the collection."""
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")

        del self._tasks[task_id]

    def toggle_task(self, task_id: int) -> Task:
        """Toggles the completion status of a task."""
        if task_id not in self._tasks:
            raise KeyError(f"Task with ID {task_id} not found")

        task = self._tasks[task_id]
        task.is_completed = not task.is_completed
        return task
