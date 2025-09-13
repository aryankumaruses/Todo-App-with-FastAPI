from fastapi import Depends,HTTPException,Request
from sqlalchemy.orm import Session
from dtos import *
from database import get_db
from models import *
from dependencies import get_username

# User API controllers
def create_User(body:UserSchema,db:Session=Depends(get_db)):
    currentUser = get_username(body.username,db)
    
    if currentUser:
        raise HTTPException(409,detail="username already exists")

    data = body.model_dump()
    newUser = User(**data)
    db.add(newUser)
    db.commit()
    db.refresh(newUser)
    
    return {"status":"Done",
            "data":data}
    
    
def get_User(req:Request,db:Session):
    user_id = req.query_params.get("id",None)
    if not user_id:
        raise HTTPException(404,detail="user not found")
    
    data = db.query(User).filter(User.id == user_id).first()
    return {"status":"Done",
            "data":data}
    
def update_User(user_id:int,req:Request,body:UserSchema,db:Session):
    # currentUser = get_username(body.username)
    if not user_id:
        raise HTTPException(status_code=404, detail="Id not entered")
    currentUser = db.query(User).filter(User.id==user_id).first()
    if not currentUser:
        raise HTTPException(status_code=404, detail="User not found")
    
    update_data = body.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(currentUser, key, value)
        
    db.add(currentUser)
    db.commit()
    db.refresh(currentUser)
        
    return {"status":"Done",
            "message":"user is updated"}

def delete_User(req:Request,db:Session):
    user_id = req.query_params.get("user_id",None)
    if not user_id:
        raise HTTPException(status_code=404, detail="Id not entered")
    currentUser = db.query(User).filter(User.id==user_id).first()
    if not currentUser:
        raise HTTPException(status_code=404, detail="User not found")
    
    db.delete(currentUser)
    db.commit()
    
    return {"message": f"User with id {user_id} deleted successfully"}
    
# Todo API controllers
def add_Task(payload: TodoSchema, db: Session = Depends(get_db)):
    new_task = Todo(
        title=payload.title,
        description=payload.description,
        priority=payload.priority,
        start_date=payload.start_date,
        end_date=payload.end_date,
        user_id=payload.user_id
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return {"message": "Task added successfully", "task": new_task}

def get_Task(db: Session = Depends(get_db)):
    tasks = db.query(Todo).all()
    return tasks

def get_Task_with_User(db: Session = Depends(get_db)):
    data = db.query(User, Todo).join(Todo, User.id == Todo.user_id).all()
    response = []
    for user, todo in data:
        response.append({
            "user": {
                "id": user.id,
                "name": user.name,
                "username": user.username,
                "mobile": user.mobile
            },
            "todo": {
                "id": todo.id,
                "title": todo.title,
                "description": todo.description,
                "priority": todo.priority,
                "start_date": todo.start_date,
                "end_date": todo.end_date
            }
        })
    return response

def update_Task(task_id: int, payload: TodoSchema, db: Session = Depends(get_db)):
    task = db.query(Todo).filter(Todo.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task.title = payload.title
    task.description = payload.description
    task.priority = payload.priority
    task.start_date = payload.start_date
    task.end_date = payload.end_date
    db.commit()
    db.refresh(task)
    return {"message": "Task updated successfully", "task": task}

def remove_Task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Todo).filter(Todo.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return {"message": f"Task with id {task_id} deleted successfully"}

def get_Todos_By_User(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    todos = db.query(Todo).filter(Todo.user_id == user_id).all()
    return {
        "user": {
            "id": user.id,
            "name": user.name,
            "username": user.username,
            "mobile": user.mobile
        },
        "todos": todos
    }