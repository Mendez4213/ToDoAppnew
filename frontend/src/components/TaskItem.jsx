import React from "react";
import api from "../api/api";

function TaskItem({ task, fetchTasks }) {
  const toggleComplete = async () => {
    await api.put(`/tasks/${task.id}`, {
      ...task,
      completed: !task.completed,
    });
    fetchTasks();
  };

  const deleteTask = async () => {
    await api.delete(`/tasks/${task.id}`);
    fetchTasks();
  };

  return (
    <div style={{ marginBottom: "10px" }}>
      <input
        type="checkbox"
        checked={task.completed}
        onChange={toggleComplete}
      />
      <span
        style={{
          textDecoration: task.completed ? "line-through" : "none",
          marginLeft: "8px",
        }}
      >
        {task.title}
      </span>
      <button onClick={deleteTask} style={{ marginLeft: "10px" }}>
        ❌
      </button>
    </div>
  );
}

export default TaskItem;
