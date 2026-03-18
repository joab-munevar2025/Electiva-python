from sqlalchemy import Column, BigInteger, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database.connection import Base

from models.tenant import Tenant

class Channel(Base):
    __tablename__ = "channel"

    id = Column(BigInteger, primary_key=True)
    tenant_id = Column(BigInteger, ForeignKey("tenant.id"))
    type = Column(String)
    bot_token = Column(String)
    is_active = Column(Boolean)

    tenant = relationship(Tenant)