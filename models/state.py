from sqlalchemy import Column, BigInteger, String
from database.connection import Base

class State(Base):
    __tablename__ = "state"

    id = Column(BigInteger, primary_key=True)
    name = Column(String)