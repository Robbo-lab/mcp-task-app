import unittest

from starlette import status

from app.api.task_handler import TaskHandler
from app.core.exceptions import APIException
from app.data.database_objects import DBTask
from app.data.pydantic_objects import PLTask, TaskType
from app.services.database import LocalSession, clear_table


class TaskTests(unittest.TestCase):
    def setUp(self):
        self.session = LocalSession()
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
        self.example_dbtask = [
            PLTask(
                id=1,
                name="Task1",
                type="Agriculture",
                description="Give names for 100 plants",
                completed=False,
            ),
            PLTask(
                id=2,
                name="Task2",
                type="Construction",
                description="Give price for new airport",
                completed=True,
            ),
        ]

    def tearDown(self):
        self.session.close()

    def test_creating_tasks(self):
        task1 = TaskHandler.create_task(
            "Task1", "Agriculture", "Give names for 100 plants", False
        )
        task2 = TaskHandler.create_task(
            "Task2", "Construction", "Give price for new airport", True
        )

        self.assertEqual(self.example_pltasks[0], task1)
        self.assertEqual(self.example_pltasks[1], task2)

    def test_adding_task_to_db(self):
        clear_table(self.session, DBTask)
        self.assertEqual(
            self.example_dbtask[0],
            TaskHandler.add_task_to_db(self.session, self.example_pltasks[0]),
        )
        self.assertEqual(
            self.example_dbtask[1],
            TaskHandler.add_task_to_db(self.session, self.example_pltasks[1]),
        )

    def test_finding_task_by_name(self):
        clear_table(self.session, DBTask)
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[0])
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[1])

        self.assertEqual(
            self.example_dbtask[0], TaskHandler.get_task_by_name(self.session, "Task1")
        )
        self.assertEqual(
            self.example_dbtask[1], TaskHandler.get_task_by_name(self.session, "Task2")
        )

    def test_finding_task_by_id(self):
        clear_table(self.session, DBTask)
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[0])
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[1])

        self.assertEqual(
            self.example_dbtask[0], TaskHandler.get_task_by_id(self.session, 1)
        )
        self.assertEqual(
            self.example_dbtask[1], TaskHandler.get_task_by_id(self.session, 2)
        )

    def test_deleting_tasks(self):
        clear_table(self.session, DBTask)
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[0])
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[1])

        TaskHandler.delete_task(self.session, "Task1")
        TaskHandler.delete_task(self.session, "Task2")

        self.assertIsNone(TaskHandler.get_task_by_name(self.session, "Task1"))
        self.assertIsNone(TaskHandler.get_task_by_name(self.session, "Task2"))

    def test_deleting_nonexistent_task(self):
        clear_table(self.session, DBTask)

        with self.assertRaises(APIException) as context:
            TaskHandler.delete_task(self.session, "Unknown task")

        self.assertEqual(
            context.exception.status_code,
            status.HTTP_404_NOT_FOUND,
        )

    def test_completing_nonexistent_task(self):
        clear_table(self.session, DBTask)

        task = PLTask(
            id=999999,
            name="Unknown task",
            type="Testing",
            description="Nonexistent task",
            completed=False,
        )

        with self.assertRaises(APIException) as context:
            TaskHandler.complete_task(self.session, task)

        self.assertEqual(
            context.exception.status_code,
            status.HTTP_404_NOT_FOUND,
        )

    def test_list_tasks_and_filtering(self):
        clear_table(self.session, DBTask)
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[0])
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[1])

        tasks = TaskHandler.list_tasks(self.session)
        self.assertEqual(self.example_dbtask, tasks)
        tasks = TaskHandler.list_tasks(self.session, TaskType.AGRICULTURE)
        self.assertEqual([self.example_dbtask[0]], tasks)

        tasks = TaskHandler.list_tasks(self.session, TaskType.CONSTRUCTION)
        self.assertEqual([self.example_dbtask[1]], tasks)

    def test_completing_task(self):
        clear_table(self.session, DBTask)
        task = TaskHandler.add_task_to_db(self.session, self.example_pltasks[0])
        task = TaskHandler.complete_task(self.session, task)

        etask = self.example_dbtask[0]
        etask.completed = True
        etask.task_ended = task.task_ended
        self.assertEqual(etask, task)

    def test_updating_task_changes_only_given_fields(self):
        clear_table(self.session, DBTask)
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[0])

        task = TaskHandler.update_task(
            self.session, "Task1", PLTask(description="Give names for 200 plants")
        )

        self.assertEqual(task.description, "Give names for 200 plants")
        self.assertEqual(task.name, "Task1")
        self.assertEqual(task.type, "Agriculture")
        self.assertEqual(TaskHandler.get_task(self.session, 1), task)

    def test_updating_task_by_id_can_rename(self):
        clear_table(self.session, DBTask)
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[0])

        task = TaskHandler.update_task(self.session, 1, PLTask(name="Renamed"))

        self.assertEqual(task.name, "Renamed")
        self.assertFalse(TaskHandler.get_task(self.session, "Task1"))

    def test_updating_nonexistent_task(self):
        clear_table(self.session, DBTask)

        with self.assertRaises(APIException) as context:
            TaskHandler.update_task(self.session, "Unknown task", PLTask(type="X"))

        self.assertEqual(context.exception.status_code, status.HTTP_404_NOT_FOUND)

    def test_updating_task_to_existing_name(self):
        clear_table(self.session, DBTask)
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[0])
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[1])

        with self.assertRaises(APIException) as context:
            TaskHandler.update_task(self.session, "Task1", PLTask(name="Task2"))

        self.assertEqual(context.exception.status_code, status.HTTP_409_CONFLICT)

    def test_finding_nonexistent_task_by_name(self):
        clear_table(self.session, DBTask)
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[0])
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[1])

        self.assertIsNone(TaskHandler.get_task_by_name(self.session, "Task99"))

    def test_finding_nonexistent_task_by_id(self):
        clear_table(self.session, DBTask)
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[0])
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[1])

        self.assertIsNone(TaskHandler.get_task_by_id(self.session, 999))

    def test_listing_empty_database(self):
        clear_table(self.session, DBTask)

        tasks = TaskHandler.list_tasks(self.session)
        self.assertEqual([], tasks)
        tasks = TaskHandler.list_tasks(self.session, TaskType.AGRICULTURE)
        self.assertEqual([], tasks)

    def test_filtering_by_category_not_status(self):
        clear_table(self.session, DBTask)
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[0])
        TaskHandler.add_task_to_db(self.session, self.example_pltasks[1])

        task3 = PLTask(
            name="Task3",
            type="Agriculture",
            description="Identify soil types",
            completed=True,
        )
        TaskHandler.add_task_to_db(self.session, task3)

        tasks = TaskHandler.list_tasks(self.session, TaskType.AGRICULTURE)
        self.assertEqual(2, len(tasks))
        self.assertCountEqual(["Task1", "Task3"], [task.name for task in tasks])
        self.assertCountEqual([False, True], [task.completed for task in tasks])


if __name__ == "__main__":
    unittest.main()
