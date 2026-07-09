from app import db
from datetime import datetime

class TaskItem(db.Model):
    __tablename__ = 'task_items'
    
    id = db.Column(db.Integer, primary_key=True)
    task_id = db.Column(db.Integer, db.ForeignKey('tasks.id'), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    priority = db.Column(db.String(50), default='medium')
    assignee = db.Column(db.String(255))
    jira_key = db.Column(db.String(50))
    status = db.Column(db.String(50), default='todo')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'task_id': self.task_id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'assignee': self.assignee,
            'jira_key': self.jira_key,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }
