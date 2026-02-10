from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base

class Modulo(Base):
    __tablename__ = "modulos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    ruta = Column(String, nullable=False)
    icono = Column(String, nullable=True)
    estatus = Column(Boolean, default=True)
