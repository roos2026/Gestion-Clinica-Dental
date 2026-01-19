from pydantic import BaseModel
from datetime import date
from typing import Optional

class PacienteCrear(BaseModel):
    # Datos de Persona
    nombre: str
    fecha_nacimiento: date
    genero: str
    email: str
    telefono: str
    direccion: str
    documento_tipo: str
    documento_numero: str
    # Datos de Paciente
    observaciones: Optional[str] = None

class PersonaRespuesta(BaseModel):
    id: int

class PacienteRespuesta(BaseModel):
    id: int
    persona: PersonaRespuesta
    numero_historial_clinico: str
    fecha_registro: date
    observaciones: Optional[str] = None

    class Config:
        from_attributes = True