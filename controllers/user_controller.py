from database.connection import SessionLocal
from models.user import User

def create_user(data):
    db = SessionLocal()
    user = User(**data)
    db.add(user)
    db.commit()
    db.refresh(user)
    db.close()
    return user

def get_users():
    db = SessionLocal()
    users = db.query(User).all()
    db.close()
    return users

def get_user_by_id(user_id):
    db = SessionLocal()
    user = db.query(User).get(user_id)
    db.close()
    return user

def update_user(user_id, data):
    db = SessionLocal()
    user = db.query(User).get(user_id)
    if user:
        for key, value in data.items():
            setattr(user, key, value)
        db.commit()
        db.refresh(user)
    db.close()
    return user

def delete_user(user_id):
    db = SessionLocal()
    user = db.query(User).get(user_id)
    if user:
        db.delete(user)
        db.commit()
    db.close()