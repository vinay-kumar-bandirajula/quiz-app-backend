import os
import pytz
import jwt
import logging
from bson.objectid import ObjectId
from fastapi import Depends, HTTPException, status
from fastapi.responses import JSONResponse
from src.databases.mongodb import db
from fastapi.security import OAuth2PasswordBearer, HTTPAuthorizationCredentials, HTTPBearer
from dotenv import load_dotenv

load_dotenv()
ist = pytz.timezone('Asia/Kolkata')

# Read the secret key and algorithm from environment variables
SECRET_KEY = os.environ["SECRET_KEY"]
ALGORITHM = os.environ["ALGORITHM"]
security = HTTPBearer()
def authenticate_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
            )
        logged_info =db.token.find_one({"user_id": user_id})
        if logged_info is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="user logged out, please login again"
            )
        info = db.users.find_one({"_id" : ObjectId(user_id)})
        if info is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="email is not present in db"
            )
        return info
    except jwt.ExpiredSignatureError:
        raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="token expired"
            )
    except jwt.InvalidTokenError:
        raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token"
            )