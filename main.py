from fastapi import FastAPI,HTTPException,Depends
from sqlalchemy.orm import Session
from database import engine,sessionmaker,SessionLocal,Base
import models
import schemas

Base.metadata.create_all(bind=engine)

app=FastAPI(title="FastAPI MSSQL Todo API")

# DI

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/todos",response_model=schemas.TodoResponse)
def Create_todo(todo:schemas.TodoCreate,db:Session=Depends(get_db)):
    db_todo=models.Todo(title=todo.title, description=todo.description)

    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

# READ ALL
@app.get("/todos", response_model=list[schemas.TodoResponse])
def read_todos(db: Session = Depends(get_db)):
    return db.query(models.Todo).all()

# READ ONE
@app.get("/todos/{todo_id}", response_model=schemas.TodoResponse)
def read_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

# UPDATE
@app.put("/todos/{todo_id}", response_model=schemas.TodoResponse)
def update_todo(todo_id: int, updated: schemas.TodoCreate, db: Session = Depends(get_db)):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    todo.title = updated.title
    todo.description = updated.description
    db.commit()
    db.refresh(todo)
    return todo

# DELETE
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    db.delete(todo)
    db.commit()
    return {"message": "Todo deleted successfully"}



