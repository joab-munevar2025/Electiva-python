from database.connection import SessionLocal
from models.role import Role

def create_role(data):
    db = SessionLocal()
    role = Role(**data)
    db.add(role)
    db.commit()
    db.refresh(role)
    db.close()
    return role

def get_roles():
    db = SessionLocal()
    roles = db.query(Role).all()
    db.close()
    return roles