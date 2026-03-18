from sqlalchemy import Column, BigInteger, String, Boolean, ForeignKey, DECIMAL
from sqlalchemy.orm import relationship
from database.connection import Base

from models.tenant import Tenant

class Service(Base):
    __tablename__ = "service"

    id = Column(BigInteger, primary_key=True)
    tenant_id = Column(BigInteger, ForeignKey("tenant.id"))
    name = Column(String)
    price = Column(DECIMAL)
    is_active = Column(Boolean)

    tenant = relationship(Tenant)