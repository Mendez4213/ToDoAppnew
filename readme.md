Autor
Carlos Gonzalez
To-Do App — FastAPI + React

A complete task management project (To-Do App) developed with:
Backend: FastAPI + SQLite (CRUD complete)
Frontend: React + Vite + Axios

ORM: SQLAlchemy

Fully functional API with local persistence:

Create new tasks
List all tasks
Update tasks (mark as completed or edit)
Delete tasks
Filter completed/uncompleted tasks
Full communication between backend and frontend via REST API

How to run the project locally
Clone the repository

cd To-Do APP

Backend (FastAPI)

Create a Virtual Enviroment (recomended)
python -m venv venv

source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows


download dependencies 

pip install fastapi uvicorn sqlalchemy

run in the server:
uvicorn backend.main:app --reload


backend wil be responsive in:
👉 http://127.0.0.1:8000

Interactive Documentation:
http://127.0.0.1:8000/docs


Frontend (React + Vite)

cd frontend

download dependencies
npm install

run server :
npm run dev

front end will be running in :
👉 http://localhost:5173

🔄  Frontend ↔ Backend comunication

frontend comunicate with the API FastAPI via Axios:

axios.get("http://127.0.0.1:8000/tasks")

CORS was configured on the backend to allow calls coming from http://localhost:5173.

🧠 Technologies Used
Área	Stack
Frontend	React, Vite, Axios
Backend	FastAPI, SQLAlchemy
Base de Dados	SQLite
Python, JavaScript
REST API, CORS, JSON

💡 Future Changes

🔐 User Authentication (JWT)

🧩 Adding Categories and Priorities to Tasks

💾 Switching from SQLite to PostgreSQL

☁️ Deployment (Render / Vercel)

📱 Responsive Interface with Tailwind
