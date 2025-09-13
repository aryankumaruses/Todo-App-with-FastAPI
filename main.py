from fastapi import FastAPI
from sqlalchemy.orm import Session
from database import *

from userrouter import user_router
from todorouter import todo_router


app = FastAPI()
app.include_router(user_router)
app.include_router(todo_router)

Base.metadata.create_all(engine)


