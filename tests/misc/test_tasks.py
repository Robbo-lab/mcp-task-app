
import unittest

from app.api.task_handler import TaskHandler
from app.data.database_objects import DBTask
from app.data.pydantic_objects import PLTask
from app.repositories.database_task_repository import DatabaseTaskRepository
from app.services.database import LocalSession, clear_table


class TaskTests(unittest.TestCase):
    """Test task operations using the database-backed repository."""

    def setUp(self):
        """Create a database session and task handler for each test."""
        self.session = LocalSession()
        clear_table(self.session, DBTask)

        self.repository = DatabaseTaskRepository(self.session)
        self.handler = TaskHandler(self.repository)

        self.example_pltasks = [
            PLTask(
                name="Task1",
                type="Agriculture",
                description="Give names for 100 plants",
                completed=False,
            ),
            PLTask(
                name="Task2",
                type="Construction",
                description="Give price for new airport",
                completed=True,
            ),
        ]

    def tearDown(self):
        """Close the database session after each test."""
        self.session.close()

    def test_creating_tasks(self):
        """Test that task objects can be created without saving them."""
        task1 = TaskHandler.create_task(
            "Task1", "Agriculture", "Give names for 100 plants", False
        )
        task2 = TaskHandler.create_task(
            "Task2", "Construction", "Give price for new airport", True
        )

        self.assertEqual(self.example_pltasks[0], task1)
        self.assertEqual(self.example_pltasks[1], task2)

    def test_adding_task_to_db(self):
        """Test that tasks can be saved using the repository."""
        task = self.handler.add_task(self.example_pltasks[0])

        self.assertIsNotNone(task.id)
        self.assertEqual("Task1", task.name)
        self.assertEqual("Agriculture", task.type)

    def test_finding_task_by_name(self):
        """Test that tasks can be retrieved using their names."""
        task1 = self.handler.add_task(self.example_pltasks[0])
        task2 = self.handler.add_task(self.example_pltasks[1])

        found_task1 = self.handler.get_task("Task1")
        found_task2 = self.handler.get_task("Task2")

        self.assertEqual(task1.id, found_task1.id)
        self.assertEqual(task2.id, found_task2.id)
        self.assertEqual("Task1", found_task1.name)
        self.assertEqual("Task2", found_task2.name)


    def test_finding_task_by_id(self):
        """Test that tasks can be retrieved using their database IDs."""
        task1 = self.handler.add_task(self.example_pltasks[0])
        task2 = self.handler.add_task(self.example_pltasks[1])

        found_task1 = self.handler.get_task(task1.id)
        found_task2 = self.handler.get_task(task2.id)

        self.assertEqual("Task1", found_task1.name)
        self.assertEqual("Task2", found_task2.name)


    def test_deleting_tasks(self):
        """Test that tasks can be deleted using their names."""
        self.handler.add_task(self.example_pltasks[0])
        self.handler.add_task(self.example_pltasks[1])

        self.handler.delete_task("Task1")
        self.handler.delete_task("Task2")

        self.assertIsNone(self.handler.get_task("Task1"))
        self.assertIsNone(self.handler.get_task("Task2"))


    def test_list_tasks_and_filtering(self):
        """Test that tasks can be listed and filtered by their type."""
        self.handler.add_task(self.example_pltasks[0])
        self.handler.add_task(self.example_pltasks[1])

        tasks = self.handler.list_tasks()

        self.assertEqual(2, len(tasks))
        self.assertCountEqual(
            ["Task1", "Task2"],
            [task.name for task in tasks],
        )

        tasks = self.handler.list_tasks("Agriculture")

        self.assertEqual(1, len(tasks))
        self.assertEqual("Task1", tasks[0].name)


    def test_completing_task(self):
        """Test that a task can be completed and saved to the database."""
        task = self.handler.add_task(self.example_pltasks[0])

        # Retrieve the saved task so its database timestamps are available.
        task = self.handler.get_task(task.id)

        completed_task = self.handler.complete_task(task)

        self.assertTrue(completed_task.completed)
        self.assertIsNotNone(completed_task.task_ended)

        saved_task = self.handler.get_task(completed_task.id)

        self.assertTrue(saved_task.completed)
        self.assertEqual(
            completed_task.task_ended,
            saved_task.task_ended,
        )


if __name__ == "__main__":
    unittest.main()