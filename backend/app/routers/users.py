from fastapi import (
    Response, 
    Cookie, 
    File, 
    UploadFile, 
    APIRouter, 
    Depends, 
    Form, 
    Path, 
    HTTPException 
)
from app.core.database.database import get_db, engine, Base
from app.core.database.models.user import User, Token
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import Annotated
from app.core.security.security import hash_text, verify_text, create_hashed_token
from app.logger import logger
import shutil
import uuid
import os

router = APIRouter(
    prefix="/auth",
    tags=["Users"]
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok = True)


@router.post("/register")
def register(
    user_name: str = Form(...),
    user_phone_number: str = Form(...),
    user_email: str = Form(...),
    user_password: str = Form(...),
    user_description: str = Form(...),
    user_img_url: UploadFile = File(None),
    db: Session = Depends(get_db)):
    
    file_location = None
    try:
        user = db.query(User).filter( or_(User.phone_number == user_phone_number, User.email == user_email)).first()
        if user:
            raise HTTPException(status_code = 409, detail = "Bad Request, Phone Number Or Email Has Used Before.")

        if user_img_url is None:
            file_url = "/uploads/default.png"
            file_location = None

        else:
            file_path = os.path.splitext(user_img_url.filename)[1]
            unique_name = f"{uuid.uuid4()}{file_path}"
            file_url = f"/uploads/{unique_name}"
            file_location = os.path.join(UPLOAD_DIR, unique_name)

            with open(file_location, "wb") as b:
                shutil.copyfileobj(user_img_url.file, b)
        
        hashed_password = hash_text(user_password)
        new_user = User(
            name = user_name,
            phone_number = user_phone_number,
            email = user_email,
            password = hashed_password,
            description = user_description,
            photo_url = file_url
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return {
            "status": "201, created"
        }
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        logger.error(f"Error in register func: {str(e)}")
        raise HTTPException(status_code = 500, detail = "Internal Server Error.")


@router.post("/signin")
def signin(response: Response, user_email: str = Form(...), user_password: str = Form(...), db: Session = Depends(get_db)):
    
    try:
        user = db.query(User).filter(User.email == user_email).first()
        if user and verify_text(user_password, user.password):
            cookie_token = create_hashed_token()
            response.set_cookie(
                key = "session_cookie",
                value = cookie_token,
                httponly = True,
                secure = False, #THIS IS DEV.
                samesite = "lax"
            )
            new_token = Token ( token = cookie_token, expired_time = datetime.utcnow() + timedelta(days = 30), user_id = user.id )
            db.add(new_token)
            db.commit()
            db.refresh(new_token)

            return {
                "status": 200
            }
        else:
            raise HTTPException(status_code = 401, detail = "Invalid Data.")
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        logger.error(f"Error in signin func: {str(e)}")
        raise HTTPException(status_code = 500, detail = "Internal Server Error.")


@router.get("/users/me")
def get_me(session_cookie: str | None = Cookie(default = None), db: Session = Depends(get_db)):
    
    try:
        user_token = db.query(Token).filter(Token.token == session_cookie).first()
        if user_token:
            if user_token.expired_time < datetime.utcnow():
                raise HTTPException(status_code = 400, detail = "Session expired, Resignin.")
            else:
                user = db.query(User).filter(User.id == user_token.user_id).first()
                if not user:
                    raise HTTPException(status_code = 401, detail = "User not found.")
                return {
	        	    "id": user.id,
		            "name": user.name,
		            "phone_number": user.phone_number,
		            "email": user.email,
		            "description": user.description,
                    "photo_url": user.photo_url,
                }
        else:
            raise HTTPException(status_code = 401, detail = "Unauthorized.")
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        logger.error(f"Error in get_me func: {str(e)}")
        raise HTTPException(status_code = 500, detail = "Internal Server Error.")


@router.put("/edit_profile")
def edit(
    user_name: str | None = Form(...),
    user_phone_number: str | None = Form(...),
    user_email: str |None = Form(...),
    user_password: str = Form(...),
    user_description: str | None = Form(...),
    session_cookie: str | None = Cookie(default = None), 
    db: Session = Depends(get_db)):
    
    try:
        user_token = db.query(Token).filter(Token.token == session_cookie).first()
        if user_token:
            if user_token.expired_time < datetime.utcnow():
                raise HTTPException(status_code = 400, detail = "Session expired, Resignin.")
            else:
                user = db.query(User).filter(User.id == user_token.user_id).first()
                if not user:
                    raise HTTPException(status_code = 401, detail = "User not found.")
                
                if user_name is not None: user.name = user_name
                if user_phone_number is not None: user.phone_number = user_phone_number
                if user_email is not None: user.email = user_email
                if user_password: user.password = hash_text(user_password)
                if user_description is not None: user.description = user_description
                db.commit()
                db.refresh(user)
                return {
                    "status": "200, Updated successfully."
                }
        else:
            raise HTTPException(status_code = 401, detail = "Unauthorized.")
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        logger.error(f"Error in edit func: {str(e)}")
        raise HTTPException(status_code = 500, detail = "Internal Server Error.")


@router.delete("/logout")
def logout(response: Response, session_cookie: str | None = Cookie(default = None), db: Session = Depends(get_db)):

    try:
        user_token = db.query(Token).filter(Token.token == session_cookie).first()
        if user_token:
            if user_token.expired_time < datetime.utcnow():
                raise HTTPException(status_code = 400, detail = "Session expired, Resignin.")
            else:
                user = db.query(User).filter(User.id == user_token.user_id).first()
                if not user:
                    raise HTTPException(status_code = 401, detail = "User not found.")
                
                db.delete(user_token)
                response.delete_cookie(user)
                db.commit()
                return {
                    "status": "200, Deleted successfully."
                }
        else:
            raise HTTPException(status_code = 401, detail = "Unauthorized.")
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in logout func: {str(e)}")
        raise HTTPException(status_code = 500, detail = "Internal Server Error.")