from sqlalchemy import Column, BigInteger, String, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship
from database.connection import Base

from models.city import City

class Person(Base):
    __tablename__ = "person"

    id = Column(BigInteger, primary_key=True)
    first_name = Column(String)
    last_name = Column(String)
    phone = Column(String)
    city_id = Column(BigInteger, ForeignKey("city.id"))
    created_at = Column(TIMESTAMP)

    city = relationship(City)