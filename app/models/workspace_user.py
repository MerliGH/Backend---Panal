from sqlalchemy import Column, Integer, ForeignKey
from app.database import Base

class WorkspaceUser(Base):
    __tablename__ = "workspaces_usuarios"

    workspace_id = Column(
        Integer,
        ForeignKey("workspaces.id"),
        primary_key=True
    )

    usuario_id = Column(
        Integer,
        ForeignKey("usuarios.id"),
        primary_key=True
    )
