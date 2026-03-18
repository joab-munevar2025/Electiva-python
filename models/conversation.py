from sqlalchemy import Column, BigInteger, String, ForeignKey, TIMESTAMP, Integer
from sqlalchemy.orm import relationship
from database.connection import Base

from models.tenant import Tenant

class Conversation(Base):
    __tablename__ = "conversation"

    id = Column(BigInteger, primary_key=True)
    tenant_id = Column(BigInteger, ForeignKey("tenant.id"))
    chat_id = Column(String)
    visit_count = Column(Integer)
    last_interaction_at = Column(TIMESTAMP)

    tenant = relationship(Tenant)