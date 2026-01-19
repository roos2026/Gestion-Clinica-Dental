"""
Script para inicializar la base de datos y crear todas las tablas.
Ejecutar una sola vez antes de usar la API.
"""

from infraestructura.db.base import engine, Base
from infraestructura.db.modelos import (
    PersonaORM,
    PacienteORM,
    DoctorORM,
    UsuarioORM,
    TratamientoORM,
    CitaORM,
    cita_tratamientoORM
)

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    print("✓ Base de datos inicializada. Todas las tablas creadas.")
