# Anchor — Task Manager (Lab 4)

A small Django web app for keeping track of personal tasks. Each user registers their own
account and only ever sees, edits, or deletes the tasks that belong to them.

## Features

- User registration, login, and logout (`accounts` app)
- Task list dashboard with priority badges, category tags, due dates, and a "done" toggle
- Create, edit, and delete tasks through dedicated, validated forms
- Every task is owned by the user who created it — no user can view or modify another
  user's tasks, even by editing the URL
- Protected views: anonymous visitors are redirected to the login page
- CSRF protection on every POST form, POST-only destructive actions with a confirmation page
- Django messages framework for success/error feedback
- Friendly empty state when a user has no tasks yet
- Responsive layout for desktop and mobile
- Django admin configured for the `Task` model

## Technologies used

- Python 3 / Django 6.1
- SQLite (default database)
- Custom CSS (no frontend framework), Google Fonts (Playwrite VN + Inter)

## Project structure

```
anchor/
├── manage.py
├── anchor/            # project settings, root urls
├── tasks/              # task CRUD app
├── accounts/           # authentication app
├── templates/base.html # shared layout
└── static/css/style.css
```

## Installation

```bash
cd anchor
python -m venv venv
```

Activate the virtual environment:

```bash
# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the project

```bash
python manage.py migrate
python manage.py runserver
```

Open your browser at: **http://127.0.0.1:8000/**

## Creating a superuser (for the admin panel)

```bash
python manage.py createsuperuser
```

Then visit **http://127.0.0.1:8000/admin/**.

## Using the app

1. Go to `/accounts/register/` and create an account. You're logged in automatically.
2. You'll land on your task list — click **+ Add Task** to create your first task.
3. Use the pencil icon to edit a task, the checkmark to toggle it done, and the × to delete
   it (deletion asks for confirmation first).
4. Click **Logout** in the navbar to end your session, or **Login** to sign back in later.

## Notes

- `DEBUG = True` is set for local development/grading. Turn it off and set a real
  `SECRET_KEY` and `ALLOWED_HOSTS` before deploying anywhere public.
- The SQLite database (`db.sqlite3`) is created the first time you run `migrate` and is not
  included in this archive.
