from fastapi import FastAPI
from backend.api.routers import doctor
from infraestructura.db.base import Base, engine
from api.routers import pacientes, citas, tratamientos, cita_tratamiento, personas


# Crear las tablas en la base de datos al iniciar
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Gestión Clínica")

# Registrar los routers
app.include_router(pacientes.router)
app.include_router(doctor.router)
app.include_router(citas.router)
app.include_router(tratamientos.router)
app.include_router(cita_tratamiento.router)
app.include_router(personas.router)
