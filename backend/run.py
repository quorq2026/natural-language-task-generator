import os
from app import create_app, db
from app.models import Task, TaskItem, User

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'Task': Task, 'TaskItem': TaskItem, 'User': User}

if __name__ == '__main__':
    app.run(
        host=os.getenv('HOST', '0.0.0.0'),
        port=int(os.getenv('PORT', 5000)),
        debug=os.getenv('FLASK_DEBUG', True)
    )
