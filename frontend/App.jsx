import React from "react";
import TaskList from "./src/components/TaskList";
import TaskForm from "./src/components/TaskForm";

function App() {
  return (
    <div style={{ margin: "40px" }}>
      <h1>📝 To-Do App</h1>
      <TaskForm fetchTasks={() => window.location.reload()} />
      <TaskList />
    </div>
  );
}

export default App;
