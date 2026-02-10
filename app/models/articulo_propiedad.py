from sqlalchemy import Column, Integer, ForeignKey
from app.database import Base

class ArticuloPropiedad(Base):
    __tablename__ = "articulos_propiedades"

    articulo_id = Column(
        Integer,
        ForeignKey("articulos.id"),
        primary_key=True
    )

    propiedad_id = Column(
        Integer,
        ForeignKey("propiedades.id"),
        primary_key=True
    )
