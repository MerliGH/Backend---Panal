from pydantic import BaseModel

class WorkspaceBase(BaseModel):
    nombre: str
    admin_id: int

class WorkspaceCreate(WorkspaceBase):
    pass

class WorkspaceResponse(WorkspaceBase):
    id: int

    class Config:
        from_attributes = True
