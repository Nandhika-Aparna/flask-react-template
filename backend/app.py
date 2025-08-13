# C:\Users\AB\Desktop\web design\flask-react-template\backend\app.py

# C:\Users\AB\Desktop\web design\flask-react-template\backend\app.py

from flask import Flask, request, jsonify
from flask_cors import CORS
from .extensions import db, migrate

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///my_database.db"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    CORS(app)
    db.init_app(app)
    migrate.init_app(app, db)

    # Import models here to ensure they are registered with the db instance
    with app.app_context():
        from .models import Task, Comment
        db.create_all()

    # Routes
    @app.route('/')
    def hello():
        return "<h1>Hello World</h1>"

    # GET route to fetch all comments for a specific task
    @app.route('/api/tasks/<int:task_id>/comments', methods=['GET'])
    def get_comments(task_id):
        task = db.session.get(Task, task_id)
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        comments = db.session.query(Comment).filter_by(task_id=task.id).all()
        comment_list = [
            {
                'id': comment.id,
                'content': comment.content,
                'timestamp': comment.timestamp,
                'task_id': comment.task_id
            }
            for comment in comments
        ]
        return jsonify(comment_list), 200

    # POST route to add a new comment to a task
    @app.route('/api/tasks/<int:task_id>/comments', methods=['POST'])
    def create_comment(task_id):
        task = db.session.get(Task, task_id)
        if not task:
            return jsonify({'error': 'Task not found'}), 404
        
        data = request.get_json()
        if 'content' not in data:
            return jsonify({'error': 'Comment content is required'}), 400

        new_comment = Comment(
            content=data['content'],
            task_id=task.id
        )
        db.session.add(new_comment)
        db.session.commit()
        return jsonify({'message': 'Comment created successfully'}), 201

    # PUT route to update an existing comment
    @app.route('/api/comments/<int:comment_id>', methods=['PUT'])
    def update_comment(comment_id):
        comment = db.session.get(Comment, comment_id)
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404
        
        data = request.get_json()
        if 'content' not in data:
            return jsonify({'error': 'Comment content is required'}), 400

        comment.content = data['content']
        db.session.commit()
        return jsonify({'message': 'Comment updated successfully'}), 200

    # DELETE route to remove a comment
    @app.route('/api/comments/<int:comment_id>', methods=['DELETE'])
    def delete_comment(comment_id):
        comment = db.session.get(Comment, comment_id)
        if not comment:
            return jsonify({'error': 'Comment not found'}), 404
            
        db.session.delete(comment)
        db.session.commit()
        return jsonify({'message': 'Comment deleted successfully'}), 200
        
    return app