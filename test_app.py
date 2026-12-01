import unittest
from app import TaskManager

class TestTaskManager(unittest.TestCase):

    def test_add_task(self):
        manager = TaskManager()
        manager.add_task("Learn Python")

        self.assertEqual(manager.get_tasks(), ["Learn Python"])

    def test_multiple_tasks(self):
        manager = TaskManager()
        manager.add_task("Learn AWS")
        manager.add_task("Learn Docker")

        self.assertEqual(len(manager.get_tasks()), 2)


if __name__ == "__main__":
    unittest.main()