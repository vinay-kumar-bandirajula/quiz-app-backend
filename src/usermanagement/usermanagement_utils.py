from datetime import datetime
from fastapi import status,HTTPException
from fastapi.responses import JSONResponse
from src.constants import DB_COLLECTION_USERS_NAME
from src.databases.mongodb import get_db_collection
from src.usermanagement.usermanagement_helper import UserHelper
from src.usermanagement.usermanagement_encrypt_decrypt import hash_password,verify_password

helper = UserHelper()

class UserRegistration():
    def __init__(self):
        self.users_collection=get_db_collection(DB_COLLECTION_USERS_NAME)

    def get_all_users(self):
        return helper.users_serializer(self.users_collection.find())

    def create_user(self,user):
        # Check if user already exist
        fetch_user = self.users_collection.find_one({'email': user['email'].lower()})
        if fetch_user:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                detail={"msg": 'Account already exist',
                                        "status_code": status.HTTP_400_BAD_REQUEST})

        if user["role"] == "":
            user["role"] = "user"
        user['joined_on'] = datetime.utcnow()
        user['last_updated'] = datetime.utcnow()
        user['password'] = hash_password(user['password'])
        _id = self.users_collection.insert_one(user)
        user = helper.users_serializer(self.users_collection.find({"_id": _id.inserted_id}))
        return {"status": "Ok", "message": "User Created Successfully", "data": user}
    
class User:
    def __init__(self):
        self.users_collection=get_db_collection(DB_COLLECTION_USERS_NAME)
    def user_login(self, user_details):
        try:
            collection=self.users_collection
            db_user = collection.find_one({'email': user_details.email_id.lower()})
            if not db_user:
                response_content = {
                    "message":"User haven't registered with.Please register if not",
                    "status_code": 400
                }
                return JSONResponse(content=response_content, status_code=400)
            if not verify_password(user_details.password, db_user['password']):
                response_content = {
                    "message": "password incorrect",
                    "status_code": 400
                }
                return JSONResponse(content=response_content, status_code=400)
            access_token, refresh_token = helper.create_access_token_and_refresh_token(db_user)
            data = {
                "user_id" : str(db_user["_id"]),
                "name" : db_user["username"],
                "access_token": access_token,
                "refresh_token": refresh_token,
                "role" : "user" if db_user["role"] == "" else db_user["role"]
            }
            return {
                "message" : "user data fetched successfully", 
                "data" : data, 
                "status_code": 200
                }
            # return JSONResponse(content=response_content, status_code=200)
        except Exception as e:
            response_content = {
                "message":"exception occured, unable to process your request",
                "error": str(e),
                "status_code":500
            }
            return JSONResponse(content=response_content, status_code=500)
