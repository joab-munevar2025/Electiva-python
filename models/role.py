from sqlalchemy import Column, BigInteger, String
from database.connection import Base

class Role(Base):
    __tablename__ = "role"

    id = Column(BigInteger, primary_key=True)
    name = Column(String)
    description = Column(String)