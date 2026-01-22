from pydantic import BaseModel
from datetime import date
from api.schemas.persona import PersonaRespuesta

class DoctorCrear(BaseModel):
    # Referencia a Persona existente
    persona_id: int
    # Datos de Doctor
    especialidad: str
    licencia_medica: str
    fecha_ingreso: date

class DoctorRespuesta(BaseModel):
    id: int
    persona: PersonaRespuesta
    especialidad: str
    licencia_medica: str
    fecha_ingreso: date

    class Config:
        from_attributes = True