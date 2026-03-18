from sqlalchemy import Column, BigInteger, String, Boolean, ForeignKey, TIMESTAMP
from sqlalchemy.orm import relationship
from database.connection import Base

from models.role import Role
from models.person import Person

class User(Base):
    __tablename__ = "user"

    id = Column(BigInteger, primary_key=True)
    person_id = Column(BigInteger, ForeignKey("person.id"))
    role_id = Column(BigInteger, ForeignKey("role.id"))
    email = Column(String)
    password_hash = Column(String)
    is_active = Column(Boolean)
    created_at = Column(TIMESTAMP)

    person = relationship(Person)
    role = relationship(Role)