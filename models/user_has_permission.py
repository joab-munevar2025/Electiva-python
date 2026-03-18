from sqlalchemy import Column, BigInteger, ForeignKey
from database.connection import Base

class UserHasPermission(Base):
    __tablename__ = "user_has_permission"

    user_id = Column(BigInteger, ForeignKey("user.id"), primary_key=True)
    permission_id = Column(BigInteger, ForeignKey("permission.id"), primary_key=True)