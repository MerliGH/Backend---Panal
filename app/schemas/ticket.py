from pydantic import BaseModel

class TicketCreate(BaseModel):
    descripcion: str
    estado_id: int
    workspace_id: int

class TicketResponse(TicketCreate):
    id: int

    class Config:
        from_attributes = True
