from pydantic import BaseModel

class UserBase(BaseModel):
    nombre: str
    correo: str
    rol_id: int

class UserCreate(UserBase):
    contrasena: str

class UserResponse(UserBase):
    id: int
    estatus: bool

    class Config:
        from_attributes = True
