from fastapi import APIRouter,Depends
from fastapi.responses import JSONResponse
from src.config.jwtauth import authenticate_token,db
import src.usermanagement.usermanagement_schemas as sc
from src.usermanagement.usermanagement_helper import UserHelper
from src.usermanagement.usermanagement_utils import UserRegistration,User

helper = UserHelper()
router = APIRouter()

@router.post("/userregistration", tags=["User Api's"])
def create_user(user: sc.UserRegistrationModel):
    user = user.dict()
    if not helper.email_validation(user['email'].lower()):
        response_content = {
            "message":" Your Id doesn't exist with in the company, Please sign in with company mail id",
            "status_code": 400
        }
        return JSONResponse(content=response_content, status_code=400)
    user_registration_obj=UserRegistration()
    return user_registration_obj.create_user(user)

@router.get("/userdetails", tags=["User Api's"])
def create_user():
    user_registration_obj=UserRegistration()
    return user_registration_obj.get_all_users()

@router.post("/login", tags=["User Api's"])
def user_login(user_details: sc.UserLoginModel):
    try:
        user = User()
        return user.user_login(user_details)
    except Exception as e:
        response_content = {
            "message":"exception occured unable to process request",
            "status": 500
        }
        return JSONResponse(content=response_content, status_code=500)

@router.get('/logout', tags=["User Api's"])
def logout(user=Depends(authenticate_token)):
    db.token.delete_many({"user_id" : str(user["_id"])})
    response_content = {
        "message" : "user logout successfully",
        "status_code" : 200
    }
    return JSONResponse(content=response_content, status_code=200)