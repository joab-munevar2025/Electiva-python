from sqlalchemy import Column, BigInteger, ForeignKey
from database.connection import Base

class RoleHasPermission(Base):
    __tablename__ = "role_has_permission"

    role_id = Column(BigInteger, ForeignKey("role.id"), primary_key=True)
    permission_id = Column(BigInteger, ForeignKey("permission.id"), primary_key=True)