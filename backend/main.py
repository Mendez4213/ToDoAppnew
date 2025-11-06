from fastapi import FastAPI, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from backend import models, schemas, database, crud
from backend.database import SessionLocal, engine

# Criar as tabelas no SQLite (caso ainda não existam)
models.Base.metadata.create_all(bind=engine)

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="ToDo API com SQLite")

# Configurar o CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permitir todas as origens
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependência da sessão da base de dados
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Rota inicial (teste)
@app.get("/")
def root():
    return {"message": "API ToDo with SQLite database"}

# Obter tarefas (com filtro opcional)
@app.get("/tasks", response_model=List[schemas.Task])
def get_tasks(
    completed: Optional[bool] = Query(None, description="filter by completion status"),
    db: Session = Depends(get_db)
):
    return crud.get_tasks(db, completed=completed)

# Criar uma nova tarefa
@app.post("/tasks", response_model=schemas.Task)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, task)

# Atualizar tarefa existente
@app.put("/tasks/{task_id}", response_model=schemas.Task)
def update_task(task_id: int, updated_task: schemas.TaskCreate, db: Session = Depends(get_db)):
    updated = crud.update_task(db, task_id, updated_task)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated

# Apagar uma tarefa
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_task(db, task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}
