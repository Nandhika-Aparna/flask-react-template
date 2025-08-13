import React, { useState, useEffect } from 'react';

const API_BASE_URL = 'http://localhost:5000';

const Comments = ({ taskId }) => {
    const [comments, setComments] = useState([]);
    const [newCommentContent, setNewCommentContent] = useState('');
    const [editingCommentId, setEditingCommentId] = useState(null);
    const [editingCommentContent, setEditingCommentContent] = useState('');

    useEffect(() => {
        fetchComments();
    }, [taskId]);

    const fetchComments = async () => {
        try {
            const response = await fetch(`${API_BASE_URL}/api/tasks/${taskId}/comments`);
            const data = await response.json();
            setComments(data);
        } catch (error) {
            console.error('Error fetching comments:', error);
        }
    };

    const handleAddComment = async (e) => {
        e.preventDefault();
        try {
            await fetch(`${API_BASE_URL}/api/tasks/${taskId}/comments`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ content: newCommentContent }),
            });
            setNewCommentContent('');
            fetchComments(); // Refresh the comments list
        } catch (error) {
            console.error('Error adding comment:', error);
        }
    };

    const handleUpdateComment = async (e, commentId) => {
        e.preventDefault();
        try {
            await fetch(`${API_BASE_URL}/api/comments/${commentId}`, {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ content: editingCommentContent }),
            });
            setEditingCommentId(null);
            fetchComments(); // Refresh the comments list
        } catch (error) {
            console.error('Error updating comment:', error);
        }
    };

    const handleDeleteComment = async (commentId) => {
        try {
            await fetch(`${API_BASE_URL}/api/comments/${commentId}`, {
                method: 'DELETE',
            });
            fetchComments(); // Refresh the comments list
        } catch (error) {
            console.error('Error deleting comment:', error);
        }
    };

    return (
        <div className="comments-section">
            <h3>Comments</h3>
            <form onSubmit={handleAddComment} className="add-comment-form">
                <input
                    type="text"
                    value={newCommentContent}
                    onChange={(e) => setNewCommentContent(e.target.value)}
                    placeholder="Add a new comment..."
                    required
                />
                <button type="submit">Add Comment</button>
            </form>
            <ul className="comment-list">
                {comments.map((comment) => (
                    <li key={comment.id} className="comment-item">
                        {editingCommentId === comment.id ? (
                            <form onSubmit={(e) => handleUpdateComment(e, comment.id)} className="edit-comment-form">
                                <input
                                    type="text"
                                    value={editingCommentContent}
                                    onChange={(e) => setEditingCommentContent(e.target.value)}
                                    required
                                />
                                <button type="submit">Save</button>
                                <button type="button" onClick={() => setEditingCommentId(null)}>Cancel</button>
                            </form>
                        ) : (
                            <div className="comment-display">
                                <p className="comment-content">{comment.content}</p>
                                <div className="comment-actions">
                                    <button onClick={() => {
                                        setEditingCommentId(comment.id);
                                        setEditingCommentContent(comment.content);
                                    }}>Edit</button>
                                    <button onClick={() => handleDeleteComment(comment.id)}>Delete</button>
                                </div>
                            </div>
                        )}
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default Comments;