from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from app.database import Base

class OrdenServicio(Base):
    __tablename__ = "ordenes_servicio"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, nullable=False)
    descripcion = Column(String, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)

    workspace_id = Column(Integer, ForeignKey("workspaces.id"), nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    tipo_id = Column(Integer, ForeignKey("tipo_ordenes.id"), nullable=False)
    estado_id = Column(Integer, ForeignKey("estado_ordenes.id"), nullable=False)
