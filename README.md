# Django To-Do Application

## Features
- Create, Read, Update, Delete tasks
- Login & Logout using Django authentication
- Custom Access Denied page for unauthorized access
- Raw SQL used (No Django ORM for tasks)
- Bootstrap-based modern UI
- REST APIs for task operations

## Tech Stack
- Django (Function-Based Views)
- SQLite
- Raw SQL (connection.cursor)
- HTML + Bootstrap 5

## Database Table
CREATE TABLE tasks_task (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    due_date TEXT,
    status TEXT DEFAULT 'pending',
    created_at TEXT,
    updated_at TEXT
);

## How It Works
- Home page (/login) is public
- Add/Edit/Delete pages require login
- Unauthorized access redirects to Access Denied page
- All task operations use raw SQL

## Run Project
pip install django
python manage.py runserver

Open: http://127.0.0.1:8000/

## Create User
python manage.py createsuperuser

usersname - admin
password -  12345

## Test Case Run
python manage.py test
