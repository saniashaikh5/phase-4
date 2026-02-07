import React, { useState, useEffect } from 'react';
import TaskForm from './TaskForm'; // Import TaskForm
import Chat from './Chat'; // Import Chat

function TaskList() {
  const [tasks, setTasks] = useState([]);
  const [message, setMessage] = useState('');
  const [showTaskForm, setShowTaskForm] = useState(false);
  const [editingTask, setEditingTask] = useState(null); // Task being edited
  const [conversation, setConversation] = useState([]);
  const apiUrl = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    setMessage('');
    const token = localStorage.getItem('accessToken');
    if (!token) {
      setMessage('You need to be logged in to view tasks.');
      return;
    }

    try {
      const response = await fetch(`${apiUrl}/tasks/`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`,
        },
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to fetch tasks');
      }

      const data = await response.json();
      setTasks(data);
    } catch (error) {
      setMessage(error.message);
    }
  };

  const handleTaskSaved = () => {
    setShowTaskForm(false);
    setEditingTask(null);
    fetchTasks(); // Refresh tasks after save
  };

  const handleCreateClick = () => {
    setEditingTask(null); // Ensure no task is being edited
    setShowTaskForm(true);
  };

  const handleEditClick = (task) => {
    setEditingTask(task);
    setShowTaskForm(true);
  };

  const handleDeleteClick = async (taskId) => {
    if (!window.confirm('Are you sure you want to delete this task?')) {
      return;
    }

    setMessage('');
    const token = localStorage.getItem('accessToken');
    if (!token) {
      setMessage('You need to be logged in to delete tasks.');
      return;
    }

    try {
      const response = await fetch(`${apiUrl}/tasks/${taskId}`, {
        method: 'DELETE',
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to delete task');
      }

      setMessage('Task deleted successfully!');
      fetchTasks(); // Refresh tasks after deletion
    } catch (error) {
      setMessage(error.message);
    }
  };

  const handleCancelForm = () => {
    setShowTaskForm(false);
    setEditingTask(null);
  };

  const handleSendMessage = async (userMessage) => {
    const token = localStorage.getItem('accessToken');
    if (!token) {
      setMessage('You must be logged in to use the chat.');
      return;
    }

    const newConversation = [...conversation, { sender: 'user', text: userMessage }];
    setConversation(newConversation);

    try {
      const response = await fetch(`${apiUrl}/chat/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`,
        },
        body: JSON.stringify({ message: userMessage }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to get response from chat');
      }

      const data = await response.json();
      setConversation([...newConversation, { sender: 'bot', text: data.response }]);
      
      const responseText = data.response.toLowerCase();
      if (responseText.includes('task added') || responseText.includes('marked as complete')) {
        fetchTasks();
      }

    } catch (error) {
      setConversation([...newConversation, { sender: 'bot', text: `Error: ${error.message}` }]);
    }
  };

  return (
    <div>
      <h2>Your Tasks</h2>
      {message && <p style={{ color: 'red' }}>{message}</p>}

      <div className="chat-and-tasks">
        <div className="tasks-container">
          <button onClick={handleCreateClick}>Create New Task</button>

          {showTaskForm && (
            <TaskForm
              task={editingTask}
              onSubmit={handleTaskSaved}
              onCancel={handleCancelForm}
            />
          )}

          {tasks.length === 0 && !message && !showTaskForm && <p>No tasks found. Create one!</p>}
          <ul>
            {tasks.map(task => (
              <li key={task.id}>
                {task.title} - {task.completed ? 'Completed' : 'Pending'}
                <button onClick={() => handleEditClick(task)}>Edit</button>
                <button onClick={() => handleDeleteClick(task.id)}>Delete</button>
              </li>
            ))}
          </ul>
        </div>
        <div className="chat-wrapper">
          <h2>Chat with AI Assistant</h2>
          <div className="conversation-container">
            {conversation.map((entry, index) => (
              <div key={index} className={`message ${entry.sender}`}>
                <p><strong>{entry.sender}:</strong> {entry.text}</p>
              </div>
            ))}
          </div>
          <Chat onSendMessage={handleSendMessage} />
        </div>
      </div>
    </div>
  );
}

export default TaskList;

