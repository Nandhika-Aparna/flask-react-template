import React from 'react';
import Comments from './Comments';

const Task = ({ task }) => {
    return (
        <div className="task-card">
            <h2>{task.title}</h2>
            <p>{task.description}</p>
            <Comments taskId={task.id} />
        </div>
    );
};

export default Task;