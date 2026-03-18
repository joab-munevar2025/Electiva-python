from sqlalchemy import Column, BigInteger, String, ForeignKey
from sqlalchemy.orm import relationship
from database.connection import Base

from models.state import State

class City(Base):
    __tablename__ = "city"

    id = Column(BigInteger, primary_key=True)
    name = Column(String)
    state_id = Column(BigInteger, ForeignKey("state.id"))

    state = relationship(State)