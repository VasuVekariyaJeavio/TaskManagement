import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import api from "../api/axios";
import "./EditTask.css";

export default function EditTask() {
  const { id } = useParams();
  const [task, setTask] = useState({
    title: "",
    description: "",
    priority: 1,
    completed: false,
  });

  useEffect(() => {
    api.get("/tasks/")
      .then(res => {
        const found = res.data.find(t => t.id === parseInt(id));
        if (found) setTask(found);
      });
  }, [id]);

  const handleUpdate = async (e) => {
    e.preventDefault();
    try {
      await api.patch(`/tasks/${id}`, task);
      alert("Task updated");
      window.location.href = "/";
    } catch {
      alert("Update failed");
    }
  };

  return (
    <div className="edit-task-page">
      <form className="edit-task-card" onSubmit={handleUpdate}>
        <h2>Edit Task</h2>

        <input
          placeholder="Task title"
          value={task.title}
          onChange={(e) => setTask({ ...task, title: e.target.value })}
          required
        />

        <textarea
          placeholder="Task description"
          rows="4"
          value={task.description}
          onChange={(e) => setTask({ ...task, description: e.target.value })}
        />

        <div className="priority-field">
          <label>Priority</label>
          <input
            type="number"
            min="1"
            max="5"
            value={task.priority}
            onChange={(e) =>
              setTask({ ...task, priority: Number(e.target.value) })
            }
          />
        </div>

        <label className="checkbox-field">
          <input
            type="checkbox"
            checked={task.completed}
            onChange={(e) =>
              setTask({ ...task, completed: e.target.checked })
            }
          />
          Completed
        </label>

        <button type="submit">Update Task</button>
      </form>
    </div>
  );
}
