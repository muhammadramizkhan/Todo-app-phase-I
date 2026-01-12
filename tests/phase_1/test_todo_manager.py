import unittest
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), "../../src"))

from phase_1.todo_manager import TodoManager

class TestTodoManager(unittest.TestCase):
    def setUp(self):
        self.manager = TodoManager()

    def test_add_task(self):
        task = self.manager.add_task("Test Task")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test Task")
        self.assertFalse(task.is_completed)

    def test_add_empty_task_raises_error(self):
        with self.assertRaises(ValueError):
            self.manager.add_task("   ")

    def test_view_tasks(self):
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")
        tasks = self.manager.view_tasks()
        self.assertEqual(len(tasks), 2)

    def test_update_task(self):
        self.manager.add_task("Old Title")
        self.manager.update_task(1, "New Title")
        tasks = self.manager.view_tasks()
        self.assertEqual(tasks[0].title, "New Title")

    def test_update_invalid_id_raises_error(self):
        with self.assertRaises(KeyError):
            self.manager.update_task(99, "New Title")

    def test_delete_task(self):
        self.manager.add_task("To Delete")
        self.manager.delete_task(1)
        self.assertEqual(len(self.manager.view_tasks()), 0)

    def test_toggle_task(self):
        self.manager.add_task("Toggle Me")
        task = self.manager.toggle_task(1)
        self.assertTrue(task.is_completed)
        task = self.manager.toggle_task(1)
        self.assertFalse(task.is_completed)

if __name__ == "__main__":
    unittest.main()
