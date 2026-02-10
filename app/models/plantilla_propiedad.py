from sqlalchemy import Column, Integer, ForeignKey
from app.database import Base

class PlantillaPropiedad(Base):
    __tablename__ = "plantillas_propiedades"

    plantilla_id = Column(
        Integer,
        ForeignKey("plantillas.id"),
        primary_key=True
    )

    propiedad_id = Column(
        Integer,
        ForeignKey("propiedades.id"),
        primary_key=True
    )
