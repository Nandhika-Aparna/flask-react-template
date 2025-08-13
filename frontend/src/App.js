import React from 'react';
import Task from './Task';
import './App.css'; 

const App = () => {
    // You would typically fetch this task data from your API
    const exampleTask = {
        id: 1,
        title: 'Launch a New Blog Post',
        description: 'Draft, edit, and publish the final article on the latest web design trends.',
    };

    return (
        <div className="App">
            <header className="App-header">
                <h1>Task Management App</h1>
            </header>
            <main>
                <Task task={exampleTask} />
            </main>
        </div>
    );
};

export default App;