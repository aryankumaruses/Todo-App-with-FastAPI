from fastapi import APIRouter
from controller import *
from dtos import TodoSchema

todo_router = APIRouter(prefix="/todo")



@todo_router.get("/getTask")
def getTask(db: Session = Depends(get_db)):
    return get_Task(db)

@todo_router.get("/getTaskwithUser")
def getTaskwithUser(db: Session = Depends(get_db)):
    return get_Task_with_User(db)

@todo_router.post("/addTask")
def addTask(payload: TodoSchema, db: Session = Depends(get_db)):
    return add_Task(payload, db)

@todo_router.put("/updatetask/{task_id}")
def updateTask(task_id: int, payload: TodoSchema, db: Session = Depends(get_db)):
    return update_Task(task_id, payload, db)

@todo_router.delete("/deleteTask/{task_id}")
def deleteTask(task_id: int, db: Session = Depends(get_db)):
    return remove_Task(task_id, db)

@todo_router.get("/user/{user_id}")
def getTodosByUser(user_id: int, db: Session = Depends(get_db)):
    return get_Todos_By_User(user_id, db)