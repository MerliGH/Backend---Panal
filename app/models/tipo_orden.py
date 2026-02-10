from sqlalchemy import Column, Integer, String
from app.database import Base

class TipoOrden(Base):
    __tablename__ = "tipo_ordenes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
