from database.connection import SessionLocal
from models.service import Service

def create_service(data):
    db = SessionLocal()
    service = Service(**data)
    db.add(service)
    db.commit()
    db.refresh(service)
    db.close()
    return service

def get_services():
    db = SessionLocal()
    services = db.query(Service).all()
    db.close()
    return services