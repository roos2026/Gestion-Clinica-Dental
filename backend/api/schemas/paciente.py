from pydantic import BaseModel
from datetime import date
from typing import Optional
from api.schemas.persona import PersonaRespuesta

class PacienteCrear(BaseModel):
   persona_id: int
   numero_historial_clinico: Optional[str] = None
   fecha_registro: date
   observaciones: Optional[str] = None
    
class PacienteActualizar(BaseModel):
    observaciones: Optional[str] = None


class PacienteRespuesta(BaseModel):
    id: int
    persona: PersonaRespuesta
    numero_historial_clinico: str
    fecha_registro: date
    observaciones: Optional[str] = None

    class Config:
        from_attributes = True