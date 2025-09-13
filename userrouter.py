from fastapi import APIRouter,Request
from controller import *
from dtos import UserSchema
user_router = APIRouter(prefix="/u")

# get user details
# post user details
# update user details
# delete user


@user_router.get("/getUser")
def getUser(req:Request,db:Session=Depends(get_db)):
    return get_User(req,db)

@user_router.post("/adduser")
def createUser(body:UserSchema,db:Session=Depends(get_db)):
    return create_User(body,db)

@user_router.put("/updateUser")
def updateUser(user_id:int,req:Request,body:UserSchema,db:Session=Depends(get_db)):
    user_id = req.query_params.get("user_id",None)
    return update_User(user_id,req,body,db)

@user_router.delete("/deleteUser")
def deleteUser(user_id:int,req:Request,db:Session= Depends(get_db)):
    return delete_User(req,db)


