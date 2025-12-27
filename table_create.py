from django.db import connection

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE tasks_task (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    due_date TEXT,
    status TEXT DEFAULT 'pending'
);
""")

print("Table created successfully")
