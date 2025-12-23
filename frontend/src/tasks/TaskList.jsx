import { useEffect, useState } from "react";
import api from "../api/axios";
import { Link } from "react-router-dom";
import "./TaskList.css";

export default function TaskList() {
  const [tasks, setTasks] = useState([]);

  const loadTasks = () => {
    api.get("/tasks/").then(res => setTasks(res.data));
  };

  useEffect(() => {
    loadTasks();
  }, []);

  const deleteTask = async (id) => {
    await api.delete(`/tasks/${id}`);
    loadTasks();
  };

  const completeTask = async (id) => {
    try {
      await api.patch(`/tasks/${id}`, { completed: true });
      loadTasks();
    } catch {
      alert("Failed to complete task");
    }
  };


  const sortedTasks = [...tasks].sort(
    (a, b) => b.priority - a.priority
  );

  const pendingTasks = sortedTasks.filter(task => !task.completed);
  const completedTasks = sortedTasks.filter(task => task.completed);

  const renderTask = (task) => (
    <div key={task.id} className={`task-card ${task.completed ? "done" : ""}`}>
      <h4>{task.title}</h4>
      <p>{task.description}</p>

      <div className="task-meta">
        <span>Priority: {task.priority}</span>
        <span className={`status ${task.completed ? "completed" : "pending"}`}>
          {task.completed ? "Completed" : "Pending"}
        </span>
      </div>

      <div className="task-actions">
        {!task.completed && (
          <button
            className="complete-btn"
            onClick={() => completeTask(task.id)}
          >
            Complete
          </button>
        )}

        {task.completed && (
          <button className="completed-btn" disabled>
            Completed ✓
          </button>
        )}

        <Link to={`/edit/${task.id}`} className="edit-link">
          Edit
        </Link>

        <button
          className="delete-btn"
          onClick={() => deleteTask(task.id)}
        >
          Delete
        </button>
      </div>
    </div>
  );

  return (
    <div className="task-list-page">
     
      <h2 className="section-title pending">Pending Tasks</h2>
      {pendingTasks.length === 0 && (
        <p className="empty-text">No pending tasks </p>
      )}
      <div className="task-grid">
        {pendingTasks.map(renderTask)}
      </div>

      <h2 className="section-title completed">Completed Tasks</h2>
      {completedTasks.length === 0 && (
        <p className="empty-text">No completed tasks yet</p>
      )}
      <div className="task-grid">
        {completedTasks.map(renderTask)}
      </div>
    </div>
  );
}
