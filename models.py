from sqlalchemy import Column, Integer, String, Date,ForeignKey
from database import Base

class User(Base):
    __tablename__ = "user"
    id = Column(Integer,primary_key=True,index=True)
    name= Column(String)
    username = Column(String,unique=True)
    mobile = Column(String)
    

class Todo(Base):
    __tablename__="todo"
    id = Column(Integer,primary_key=True,index=True)
    title = Column(String,unique=True)
    description = Column(String)
    priority = Column(String)
    start_date = Column(Date)
    end_date = Column(Date)
    user_id = Column(Integer,ForeignKey(User.id))
    