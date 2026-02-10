from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class Almacen(Base):
    __tablename__ = "almacen"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)

    workspace_id = Column(Integer, ForeignKey("workspaces.id"), nullable=False)
