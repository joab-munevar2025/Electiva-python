from sqlalchemy import Column, BigInteger, String
from database.connection import Base

class Permission(Base):
    __tablename__ = "permission"

    id = Column(BigInteger, primary_key=True)
    name = Column(String)
    description = Column(String)