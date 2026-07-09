from flask import Blueprint, request, jsonify
from app.services import JiraService
from app.models import TaskItem
from app import db

bp = Blueprint('jira', __name__, url_prefix='/api/jira')

jira_service = JiraService()

@bp.route('/users', methods=['GET'])
def get_users():
    """Get available Jira users"""
    try:
        users = jira_service.get_users()
        return jsonify(users), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/projects', methods=['GET'])
def get_projects():
    """Get available Jira projects"""
    try:
        projects = jira_service.get_projects()
        return jsonify(projects), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/create-issue', methods=['POST'])
def create_issue():
    """Create issue in Jira"""
    try:
        data = request.get_json()
        
        result = jira_service.create_issue(
            title=data.get('title'),
            description=data.get('description'),
            priority=data.get('priority', 'medium'),
            issue_type=data.get('issue_type', 'Task'),
            assignee=data.get('assignee')
        )
        
        # Update task item with Jira key
        if 'task_item_id' in data:
            task_item = TaskItem.query.get(data['task_item_id'])
            if task_item:
                task_item.jira_key = result['key']
                db.session.commit()
        
        return jsonify(result), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/assign-issue', methods=['POST'])
def assign_issue():
    """Assign issue to user"""
    try:
        data = request.get_json()
        
        result = jira_service.assign_issue(
            issue_key=data.get('issue_key'),
            assignee=data.get('assignee')
        )
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/add-labels', methods=['POST'])
def add_labels():
    """Add labels to issue"""
    try:
        data = request.get_json()
        
        result = jira_service.add_label(
            issue_key=data.get('issue_key'),
            labels=data.get('labels', [])
        )
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
