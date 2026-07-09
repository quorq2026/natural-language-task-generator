from flask import Blueprint, request, jsonify
from app import db
from app.models import Task, TaskItem
from app.services import TaskGeneratorService
from sqlalchemy.exc import IntegrityError

bp = Blueprint('tasks', __name__, url_prefix='/api/tasks')

task_service = TaskGeneratorService()

@bp.route('', methods=['GET'])
def list_tasks():
    """List all tasks"""
    tasks = Task.query.all()
    return jsonify([task.to_dict() for task in tasks]), 200

@bp.route('/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Get task details"""
    task = Task.query.get_or_404(task_id)
    return jsonify(task.to_dict()), 200

@bp.route('/generate', methods=['POST'])
def generate_tasks():
    """Generate tasks from natural language use case"""
    try:
        data = request.get_json()
        use_case = data.get('use_case')
        
        if not use_case:
            return jsonify({'error': 'use_case is required'}), 400
        
        # Generate tasks using Claude + LangChain
        generated_tasks, summary = task_service.generate_tasks(use_case)
        
        # Create task record in database
        task = Task(
            use_case=use_case,
            summary=summary,
            status='draft'
        )
        db.session.add(task)
        db.session.flush()
        
        # Create task items
        for gen_task in generated_tasks:
            task_item = TaskItem(
                task_id=task.id,
                title=gen_task.get('title'),
                description=gen_task.get('description'),
                priority=gen_task.get('priority', 'medium'),
                status='todo'
            )
            db.session.add(task_item)
        
        db.session.commit()
        
        return jsonify({
            'task_id': task.id,
            'summary': summary,
            'items': generated_tasks
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@bp.route('/<int:task_id>/items', methods=['POST'])
def add_task_item(task_id):
    """Add item to task"""
    try:
        task = Task.query.get_or_404(task_id)
        data = request.get_json()
        
        task_item = TaskItem(
            task_id=task_id,
            title=data.get('title'),
            description=data.get('description'),
            priority=data.get('priority', 'medium')
        )
        
        db.session.add(task_item)
        db.session.commit()
        
        return jsonify(task_item.to_dict()), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@bp.route('/<int:task_id>/items/<int:item_id>/assign', methods=['PUT'])
def assign_task_item(task_id, item_id):
    """Assign task item to user"""
    try:
        task_item = TaskItem.query.filter_by(id=item_id, task_id=task_id).get_or_404()
        data = request.get_json()
        
        task_item.assignee = data.get('assignee')
        db.session.commit()
        
        return jsonify(task_item.to_dict()), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@bp.route('/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Update task status"""
    try:
        task = Task.query.get_or_404(task_id)
        data = request.get_json()
        
        if 'status' in data:
            task.status = data['status']
        
        db.session.commit()
        return jsonify(task.to_dict()), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@bp.route('/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete task"""
    try:
        task = Task.query.get_or_404(task_id)
        db.session.delete(task)
        db.session.commit()
        return jsonify({'message': 'Task deleted'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500
