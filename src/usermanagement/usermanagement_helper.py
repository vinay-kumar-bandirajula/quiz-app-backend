import os
import jwt
import uuid
from dotenv import load_dotenv
from src.config.jwtauth import db
from datetime import datetime, timedelta
from fastapi.responses import JSONResponse

load_dotenv()

SECRET_KEY = os.environ["SECRET_KEY"]
ALGORITHM = os.environ["ALGORITHM"]
SECRT_KEY = os.environ["SECRET_KEY"]

class UserHelper:
    def __init__(self) -> None:
        pass
    def user_serializer(self, user) -> dict:
        return {
            'id': str(user["_id"]),
            'name': user["username"],
            'role': user["role"],
            'email': user["email"],
            'password': user["password"],
            'joined_on': user.get("joined_on",""),
            'last_updated': user.get("last_updated","")
        }


    def users_serializer(self, users) -> list:
        return [UserHelper().user_serializer(user) for user in users]


    def email_validation(self, email_id):
        if email_id.split('@')[1] == 'randomtrees.com':
            return True
        return False


    def get_utc_date_time_now(self):
        return datetime.utcnow().isoformat()


    def uniq_id_generator(self):
        print(str(uuid.uuid4().hex))
        return str(uuid.uuid4().hex)
    
    def create_access_token_and_refresh_token(self, user):
        try:
            access_token = jwt.encode(
                {"sub": str(user["_id"]), "exp": datetime.now() + timedelta(minutes=150)},
                SECRET_KEY,
                algorithm=ALGORITHM,
            )
            print(access_token)
            refresh_token_payload = {"sub": str(user["_id"]), "exp": datetime.now() + timedelta(days=60)}
            refresh_token = jwt.encode(
                refresh_token_payload,
                SECRET_KEY,
                algorithm=ALGORITHM,
            )
            db.token.insert_one({"user_id": str(user["_id"]), "access_token" : access_token, "refresh_token": refresh_token})
            return access_token, refresh_token
        except Exception as e:
                respnse_content = {
                    "message": "while  creating toke exception occured",
                    "error": str(e),
                    "status_code": 500
                }
                return JSONResponse(content=respnse_content, status_code=500)