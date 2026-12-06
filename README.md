# Flask SQLite To-Do List

A full CRUD to-do list web application built with Python, Flask, Flask-SQLAlchemy, and SQLite.

## Routes & Functionality
- `GET /` — View all tasks stored in SQLite
- `POST /add` — Create and save a new task
- `GET, POST /edit/<task_id>` — Edit an existing task's title and completion status
- `POST /delete/<task_id>` — Delete a task from the database

## How to Run Locally
1. Install dependencies: `pip install -r requirements.txt`
2. Run the server: `python app.py`
3. Open `http://localhost:5000/` in your web browser.
