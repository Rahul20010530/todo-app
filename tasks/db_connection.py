from datetime import datetime
from django.db import connection

now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
def create_task(title, description, due_date):
    with connection.cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO tasks_task
            (title, description, due_date, created_at, updated_at)
            VALUES (%s, %s, %s, %s, %s)
            """,
            [title, description, due_date, now, now]
        )

def update_task(task_id, title, description, due_date, status):
    with connection.cursor() as cursor:
        cursor.execute(
            """
            UPDATE tasks_task
            SET title=%s,
                description=%s,
                due_date=%s,
                status=%s,
                updated_at=%s
            WHERE id=%s
            """,
            [title, description, due_date, status, now, task_id]
        )

def get_tasks():
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM tasks_task")
        columns = [col[0] for col in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]

def get_task_by_id(task_id):
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM tasks_task WHERE id=%s", [task_id])
        row = cursor.fetchone()
        if not row:
            return None
        columns = [col[0] for col in cursor.description]
        return dict(zip(columns, row))

def delete_task(task_id):
    with connection.cursor() as cursor:
        cursor.execute(
            "DELETE FROM tasks_task WHERE id = %s",
            [task_id]
        )
