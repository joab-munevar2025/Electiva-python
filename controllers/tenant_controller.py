from database.connection import SessionLocal
from models.tenant import Tenant

def create_tenant(data):
    db = SessionLocal()
    tenant = Tenant(**data)
    db.add(tenant)
    db.commit()
    db.refresh(tenant)
    db.close()
    return tenant

def get_tenants():
    db = SessionLocal()
    tenants = db.query(Tenant).all()
    db.close()
    return tenants