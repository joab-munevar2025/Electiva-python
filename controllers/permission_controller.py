from database.connection import SessionLocal
from models.permission import Permission

def create_permission(data):
    db = SessionLocal()
    permission = Permission(**data)
    db.add(permission)
    db.commit()
    db.refresh(permission)
    db.close()
    return permission

def get_permissions():
    db = SessionLocal()
    permissions = db.query(Permission).all()
    db.close()
    return permissions