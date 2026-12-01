
import unittest
from datetime import datetime, timedelta
from unittest.mock import Mock

from fastapi import HTTPException

from app.api.task_handler import TaskHandler
from app.data.pydantic_objects import PLTask
from app.repositories.task_repository import TaskRepository


class TaskHandlerTests(unittest.TestCase):
    """Test task handler business logic using a mocked repository."""

    def setUp(self):
        """Create a mocked repository and task handler for each test."""
        self.repository = Mock(spec=TaskRepository)
        self.handler = TaskHandler(self.repository)

        self.example_task = PLTask(
            id=1,
            name="Task1",
            type="Agriculture",
            description="Give names for 100 plants",
            completed=False,
        )

    def test_add_task(self):
        """Test that adding a task delegates to the repository."""
        self.repository.add.return_value = self.example_task

        result = self.handler.add_task(self.example_task)

        self.repository.add.assert_called_once_with(self.example_task)
        self.assertEqual(self.example_task, result)

    def test_get_task_by_name(self):
        """Test that retrieving a task by name uses the correct repository method."""
        self.repository.get_by_name.return_value = self.example_task

        result = self.handler.get_task("Task1")

        self.repository.get_by_name.assert_called_once_with("Task1")
        self.assertEqual(self.example_task, result)

    def test_get_task_by_id(self):
        """Test that retrieving a task by ID uses the correct repository method."""
        self.repository.get_by_id.return_value = self.example_task

        result = self.handler.get_task(1)

        self.repository.get_by_id.assert_called_once_with(1)
        self.assertEqual(self.example_task, result)

    def test_get_task_not_found(self):
        """Test that retrieving a missing task returns None."""
        self.repository.get_by_name.return_value = None

        result = self.handler.get_task("MissingTask")

        self.assertIsNone(result)

    def test_get_task_invalid_identifier(self):
        """Test that an invalid task identifier raises a TypeError."""
        with self.assertRaises(TypeError):
            self.handler.get_task(None)

    def test_delete_task(self):
        """Test that deleting a task delegates to the repository."""
        self.handler.delete_task("Task1")

        self.repository.delete.assert_called_once_with("Task1")

    def test_delete_task_invalid_identifier(self):
        """Test that deleting a task with an invalid identifier raises a TypeError."""
        with self.assertRaises(TypeError):
            self.handler.delete_task(None)

    def test_list_tasks(self):
        """Test that listing tasks delegates to the repository."""
        self.repository.list.return_value = [self.example_task]

        result = self.handler.list_tasks()

        self.repository.list.assert_called_once_with(None)
        self.assertEqual([self.example_task], result)

    def test_list_tasks_by_type(self):
        """Test that filtering tasks delegates the requested type to the repository."""
        self.repository.list.return_value = [self.example_task]

        result = self.handler.list_tasks("Agriculture")

        self.repository.list.assert_called_once_with("Agriculture")
        self.assertEqual([self.example_task], result)

    def test_complete_task(self):
        """Test that completing a task updates it through the repository."""
        self.example_task.task_started = datetime.now()
        self.repository.update.return_value = self.example_task

        result = self.handler.complete_task(self.example_task)

        self.repository.update.assert_called_once_with(self.example_task)
        self.assertTrue(result.completed)
        self.assertIsNotNone(result.task_ended)

    def test_complete_task_without_id(self):
        """Test that completing a task without an ID raises an HTTPException."""
        self.example_task.id = None

        with self.assertRaises(HTTPException) as context:
            self.handler.complete_task(self.example_task)

        self.assertEqual(400, context.exception.status_code)

    def test_complete_task_not_found(self):
        """Test that completing a task that cannot be updated raises an HTTPException."""
        self.repository.update.return_value = None

        with self.assertRaises(HTTPException) as context:
            self.handler.complete_task(self.example_task)

        self.assertEqual(404, context.exception.status_code)

    def test_complete_task_repository_error(self):
        """Test that repository errors are converted into HTTPExceptions."""
        self.repository.update.side_effect = RuntimeError("Database error")

        with self.assertRaises(HTTPException) as context:
            self.handler.complete_task(self.example_task)

        self.assertEqual(500, context.exception.status_code)
        self.assertEqual("Database error", context.exception.detail)

    def test_task_run_duration(self):
        """Test that task duration is calculated correctly."""
        start_time = datetime(2026, 1, 1, 10, 0, 0)
        end_time = start_time + timedelta(seconds=120)

        self.example_task.task_started = start_time
        self.example_task.task_ended = end_time

        result = TaskHandler.task_run_duration(self.example_task)

        self.assertEqual(120.0, result)

    def test_task_run_duration_without_end_time(self):
        """Test that calculating an unfinished task duration raises an HTTPException."""
        self.example_task.task_started = datetime.now()
        self.example_task.task_ended = None

        with self.assertRaises(HTTPException) as context:
            TaskHandler.task_run_duration(self.example_task)

        self.assertEqual(500, context.exception.status_code)


if __name__ == "__main__":
    unittest.main()
