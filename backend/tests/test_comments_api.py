# backend/tests/test_comments_api.py
# C:\Users\AB\Desktop\web design\flask-react-template\backend\tests\test_comments_api.py

import pytest
from backend.app import create_app, db
from backend.models import Task, Comment
#...

@pytest.fixture(scope='module')
def client():
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:' # Use an in-memory database for testing
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client
        with app.app_context():
            db.drop_all()

#... (rest of your tests)

def test_create_comment(client):
    # First, create a task to associate the comment with
    client.post('/api/tasks', json={'title': 'Test Task'})

    # Then, create a comment for that task
    response = client.post('/api/tasks/1/comments', json={'content': 'This is a test comment'})
    assert response.status_code == 201
    assert b'Comment created successfully' in response.data

def test_get_comments(client):
    # Assuming a task and comment exist from a previous test or setup
    response = client.get('/api/tasks/1/comments')
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) == 1
    assert data[0]['content'] == 'This is a test comment'

def test_update_comment(client):
    # Create a task and a comment first
    client.post('/api/tasks', json={'title': 'Update Test Task'})
    client.post('/api/tasks/1/comments', json={'content': 'Old comment content'})

    # Send a PUT request to update the comment with a new title
    update_data = {'content': 'Updated comment content'}
    response = client.put('/api/comments/1', json=update_data)
    assert response.status_code == 200
    
    # Verify the comment was actually updated in the database
    updated_comment = Comment.query.get(1)
    assert updated_comment.content == 'Updated comment content'

def test_delete_comment(client):
    # Create a task and a comment
    client.post('/api/tasks', json={'title': 'Delete Test Task'})
    client.post('/api/tasks/1/comments', json={'content': 'Comment to be deleted'})

    # Send a DELETE request to the comment's endpoint
    response = client.delete('/api/comments/1')
    assert response.status_code == 200

    # Verify the comment no longer exists
    deleted_comment = Comment.query.get(1)
    assert deleted_comment is None

# ... (add more tests for PUT and DELETE endpoints)