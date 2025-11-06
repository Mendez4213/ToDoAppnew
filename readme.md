👨‍💻 Autor
Carlos Gonzalez


📝 To-Do App — FastAPI + React

Um projeto completo de gestão de tarefas (To-Do App) desenvolvido com:

Backend: FastAPI + SQLite (CRUD completo)

Frontend: React + Vite + Axios

ORM: SQLAlchemy

API totalmente funcional com persistência local

🚀 Funcionalidades

✅ Criar novas tarefas
✅ Listar todas as tarefas
✅ Atualizar tarefas (marcar como concluída ou editar)
✅ Apagar tarefas
✅ Filtrar tarefas concluídas/não concluídas
✅ Comunicação total entre backend e frontend via API REST

To-Do APP/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── database.py
│   └── tasks.db          ← Base de dados SQLite
│
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   ├── components/
│   │   │   ├── TaskList.jsx
│   │   │   ├── TaskForm.jsx
│   │   │   └── TaskItem.jsx
│   │   └── services/api.js
│   └── ...
│
└── README.md


⚙️ Como correr o projeto localmente
1️⃣ Clonar o repositório

git clone https://github.com/teu-username/todo-app.git
cd To-Do APP

2️⃣ Backend (FastAPI)

Criar e ativar ambiente virtual (recomendado):

python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows


intalar dependencias

pip install fastapi uvicorn sqlalchemy

correr num servidor:
uvicorn backend.main:app --reload


O backend estará disponível em:
👉 http://127.0.0.1:8000

📖 Documentação interativa: http://127.0.0.1:8000/docs


Frontend (React + Vite)

Entrar na pasta do frontend:
cd frontend

intalar dependencias
npm install

correr o servidor de desenvolvimento
npm run dev

O frontend estará disponível em:
👉 http://localhost:5173

🔄 Comunicação Frontend ↔ Backend

O frontend comunica com a API FastAPI via Axios:

axios.get("http://127.0.0.1:8000/tasks")

O CORS foi configurado no backend para permitir chamadas vindas de http://localhost:5173.

🧠 Tecnologias Utilizadas
Área	Stack
Frontend	React, Vite, Axios
Backend	FastAPI, SQLAlchemy
Base de Dados	SQLite
Linguagens	Python, JavaScript
Outros	REST API, CORS, JSON

💡 Possíveis melhorias futuras

🔐 Autenticação de utilizadores (JWT)

🧩 Adicionar categorias e prioridades às tarefas

💾 Mudar de SQLite para PostgreSQL

☁️ Deploy (Render / Vercel)

📱 Interface responsiva com Tailwind