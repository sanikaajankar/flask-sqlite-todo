import os
from flask import Flask, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import SQLAlchemyError

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Task(db.Model):
    """SQLite database model representing a to-do task."""
    __tablename__ = 'tasks'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    completed = db.Column(db.Boolean, default=False)

with app.app_context():
    db.create_all()

@app.route('/', methods=['GET'])
def index():
    """View all tasks stored in the SQLite database."""
    tasks = Task.query.order_by(Task.id.desc()).all()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    """Add a new task to SQLite."""
    title = request.form.get('title', '').strip()
    if title and len(title) <= 200:
        try:
            db.session.add(Task(title=title))
            db.session.commit()
        except SQLAlchemyError:
            db.session.rollback()
    return redirect(url_for('index'))

@app.route('/edit/<int:task_id>', methods=['GET', 'POST'])
def edit_task(task_id):
    """Edit an existing task's title or completion status."""
    task = db.get_or_404(Task, task_id)
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        if title and len(title) <= 200:
            try:
                task.title = title
                task.completed = 'completed' in request.form
                db.session.commit()
                return redirect(url_for('index'))
            except SQLAlchemyError:
                db.session.rollback()
    return render_template('edit.html', task=task)

@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    """Delete a task from SQLite by ID."""
    task = db.get_or_404(Task, task_id)
    try:
        db.session.delete(task)
        db.session.commit()
    except SQLAlchemyError:
        db.session.rollback()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=os.getenv('FLASK_DEBUG', '0') == '1')
