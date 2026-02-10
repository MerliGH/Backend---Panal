from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class Articulo(Base):
    __tablename__ = "articulos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    descripcion = Column(String)

    almacen_id = Column(Integer, ForeignKey("almacen.id"), nullable=False)
