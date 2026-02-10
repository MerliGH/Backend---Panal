from sqlalchemy import Column, Integer, String
from app.database import Base

class EstadoOrden(Base):
    __tablename__ = "estado_ordenes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
