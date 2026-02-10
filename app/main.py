from fastapi import FastAPI
from app.database import engine, Base

# MODELOS (solo para crear tablas)
from app.models import (
    workspace as workspace_model,
    plan,
    role,
    user as user_model,
    workspace_user,
    estado_ticket,
    ticket as ticket_model,
    tipo_orden,
    estado_orden,
    modulo,
    orden_servicio,
    almacen,
    articulo,
    propiedad,
    articulo_propiedad,
    plantilla,
    plantilla_propiedad
)

# ROUTERS
from app.routers import (
    workspace as workspace_router,
    user as user_router,
    ticket as ticket_router
)

app = FastAPI(
    title="Panal API",
    description="Backend SaaS para control interno de soporte técnico",
    version="1.0.0"
)

# REGISTRO DE ROUTERS
app.include_router(workspace_router.router)
app.include_router(user_router.router)
app.include_router(ticket_router.router)

# CREACIÓN DE TABLAS
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"status": "Panal API corriendo 🐝"}
