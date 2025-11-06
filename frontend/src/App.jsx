import { useState } from "react";
import TaskList from "./components/TaskList";
import TaskForm from "./components/TaskForm";

export default function App() {
  const [refresh, setRefresh] = useState(false);

  return (
    <div style={{ margin: "2rem" }}>
      <h1>🚀 To-Do App</h1>
      <TaskForm onAdd={() => setRefresh(!refresh)} />
      <TaskList key={refresh} />
    </div>
  );
}
