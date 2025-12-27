from django.test import TestCase, Client
from django.db import connection
import json

class TaskAPITest(TestCase):

    def setUp(self):
        self.client = Client()

        with connection.cursor() as cursor:
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks_task (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                due_date TEXT,
                status TEXT DEFAULT 'pending',
                created_at TEXT,
                updated_at TEXT
            );
            """)

    def test_create_task(self):
        response = self.client.post(
            "/api/tasks/",
            json.dumps({"title": "Test Task"}),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 201)

    def test_get_tasks(self):
        response = self.client.get("/api/tasks/")
        self.assertEqual(response.status_code, 200)
