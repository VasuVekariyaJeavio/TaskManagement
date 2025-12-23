import { useState } from "react";
import api from "../api/axios";
import "./CreateTask.css";

export default function CreateTask() {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [priority, setPriority] = useState(1);

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await api.post("/tasks/", {
        title,
        description,
        priority,
      });
      alert("Task created");
      window.location.href = "/";
    } catch {
      alert("Failed to create task");
    }
  };

  return (
    <div className="create-task-page">
      <form className="create-task-card" onSubmit={handleSubmit}>
        <h2>Create Task</h2>

        <input
          placeholder="Task title"
          required
          onChange={(e) => setTitle(e.target.value)}
        />

        <textarea
          placeholder="Task description"
          rows="4"
          onChange={(e) => setDescription(e.target.value)}
        />

        <div className="priority-field">
          <label>Priority</label>
          <input
            type="number"
            min="1"
            max="5"
            value={priority}
            onChange={(e) => setPriority(e.target.value)}
          />
        </div>

        <button type="submit">Create Task</button>
      </form>
    </div>
  );
}
