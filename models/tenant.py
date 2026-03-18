from sqlalchemy import Column, BigInteger, String, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship
from database.connection import Base

from models.user import User

class Tenant(Base):
    __tablename__ = "tenant"

    id = Column(BigInteger, primary_key=True)
    name = Column(String)
    booking_url = Column(String)
    owner_user_id = Column(BigInteger, ForeignKey("user.id"))
    created_at = Column(TIMESTAMP)

    owner = relationship(User)