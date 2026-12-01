
"""Test database operations provided by DatabaseTaskRepository."""

import unittest
from datetime import datetime

from app.data.database_objects import DBTask
from app.data.pydantic_objects import PLTask
from app.repositories.database_task_repository import DatabaseTaskRepository
from app.services.database import LocalSession, clear_table


class DatabaseTaskRepositoryTests(unittest.TestCase):
    """Test task storage operations using the database repository."""

    def setUp(self):
        """Create a database session and repository for each test."""
        self.session = LocalSession()
        clear_table(self.session, DBTask)

        self.repository = DatabaseTaskRepository(self.session)

        self.example_task = PLTask(
            name="Task1",
            type="Agriculture",
            description="Give names for 100 plants",
            completed=False,
        )

    def tearDown(self):
        """Close the database session after each test."""
        self.session.close()

    def test_add_task(self):
        """Test that a task can be added to the database."""
        result = self.repository.add(self.example_task)

        self.assertIsNotNone(result.id)
        self.assertEqual("Task1", result.name)

        saved_task = self.repository.get_by_id(result.id)

        self.assertIsNotNone(saved_task)
        self.assertEqual("Task1", saved_task.name)
        self.assertEqual("Agriculture", saved_task.type)

    def test_get_by_id(self):
        """Test that a task can be retrieved using its database ID."""
        added_task = self.repository.add(self.example_task)

        result = self.repository.get_by_id(added_task.id)

        self.assertIsNotNone(result)
        self.assertEqual(added_task.id, result.id)
        self.assertEqual("Task1", result.name)

    def test_get_by_id_not_found(self):
        """Test that retrieving a missing task ID returns None."""
        result = self.repository.get_by_id(9999)

        self.assertIsNone(result)

    def test_get_by_name(self):
        """Test that a task can be retrieved using its name."""
        self.repository.add(self.example_task)

        result = self.repository.get_by_name("Task1")

        self.assertIsNotNone(result)
        self.assertEqual("Task1", result.name)
        self.assertEqual("Agriculture", result.type)

    def test_get_by_name_not_found(self):
        """Test that retrieving a missing task name returns None."""
        result = self.repository.get_by_name("MissingTask")

        self.assertIsNone(result)

    def test_list_tasks(self):
        """Test that all saved tasks can be retrieved."""
        task1 = self.example_task
        task2 = PLTask(
            name="Task2",
            type="Construction",
            description="Give price for new airport",
            completed=True,
        )

        self.repository.add(task1)
        self.repository.add(task2)

        result = self.repository.list()

        self.assertEqual(2, len(result))
        self.assertCountEqual(
            ["Task1", "Task2"],
            [task.name for task in result],
        )

    def test_list_tasks_by_type(self):
        """Test that tasks can be filtered by their type."""
        task2 = PLTask(
            name="Task2",
            type="Construction",
            description="Give price for new airport",
            completed=True,
        )

        self.repository.add(self.example_task)
        self.repository.add(task2)

        result = self.repository.list("Agriculture")

        self.assertEqual(1, len(result))
        self.assertEqual("Task1", result[0].name)

    def test_list_tasks_with_no_matches(self):
        """Test that filtering with no matching tasks returns an empty list."""
        self.repository.add(self.example_task)

        result = self.repository.list("Construction")

        self.assertEqual([], result)

    def test_delete_task_by_name(self):
        """Test that a task can be deleted using its name."""
        self.repository.add(self.example_task)

        self.repository.delete("Task1")

        self.assertIsNone(self.repository.get_by_name("Task1"))

    def test_delete_task_by_id(self):
        """Test that a task can be deleted using its database ID."""
        added_task = self.repository.add(self.example_task)

        self.repository.delete(added_task.id)

        self.assertIsNone(self.repository.get_by_id(added_task.id))

    def test_delete_missing_task(self):
        """Test that deleting a task that does not exist causes no error."""
        self.repository.delete("MissingTask")

        self.assertEqual([], self.repository.list())

    def test_delete_invalid_identifier(self):
        """Test that an invalid task identifier raises a TypeError."""
        with self.assertRaises(TypeError):
            self.repository.delete(None)

    def test_update_task(self):
        """Test that an existing task can be updated in the database."""
        added_task = self.repository.add(self.example_task)

        saved_task = self.repository.get_by_id(added_task.id)
        saved_task.name = "Updated Task"
        saved_task.type = "Construction"
        saved_task.description = "Updated task description"
        saved_task.completed = True
        saved_task.task_ended = datetime.now()

        result = self.repository.update(saved_task)

        self.assertIsNotNone(result)
        self.assertEqual("Updated Task", result.name)
        self.assertEqual("Construction", result.type)
        self.assertEqual("Updated task description", result.description)
        self.assertTrue(result.completed)
        self.assertIsNotNone(result.task_ended)

        retrieved_task = self.repository.get_by_id(added_task.id)

        self.assertEqual("Updated Task", retrieved_task.name)
        self.assertTrue(retrieved_task.completed)

    def test_update_task_without_id(self):
        """Test that updating a task without an ID returns None."""
        result = self.repository.update(self.example_task)

        self.assertIsNone(result)

    def test_update_task_not_found(self):
        """Test that updating a task with an unknown ID returns None."""
        missing_task = PLTask(
            id=9999,
            name="MissingTask",
            type="Agriculture",
            description="This task does not exist",
            completed=False,
        )

        result = self.repository.update(missing_task)

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
