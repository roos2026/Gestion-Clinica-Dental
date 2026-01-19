from pydantic import BaseModel
from datetime import date

class DoctorCrear(BaseModel):
    # Datos de Persona
    nombre: str
    fecha_nacimiento: date
    genero: str
    email: str
    telefono: str
    direccion: str
    documento_tipo: str
    documento_numero: str
    # Datos de Doctor
    especialidad: str
    licencia_medica: str
    fecha_ingreso: date

class PersonaRespuesta(BaseModel):
    id: int

class DoctorRespuesta(BaseModel):
    id: int
    persona: PersonaRespuesta
    especialidad: str
    licencia_medica: str
    fecha_ingreso: date

    class Config:
        from_attributes = True