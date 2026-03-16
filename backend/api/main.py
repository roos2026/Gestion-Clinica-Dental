from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routers import citas, pacientes, tratamientos, cita_tratamiento, personas
from api.routers import doctor, usuarios


app = FastAPI()

# Permitir solicitudes desde el frontend en desarrollo (Vite usa por defecto 5173)
origins = [
    "http://localhost:3000",
	"http://localhost:5173",
	"http://127.0.0.1:5173"
]

app.add_middleware(
	CORSMiddleware,
	allow_origins=origins,
	allow_credentials=True,
	allow_methods=["*"],
	allow_headers=["*"],
)


app.include_router(citas.router)
app.include_router(pacientes.router)
app.include_router(doctor.router)
app.include_router(tratamientos.router)
app.include_router(cita_tratamiento.router)
app.include_router(personas.router)
app.include_router(usuarios.router)
