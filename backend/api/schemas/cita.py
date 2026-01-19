from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CitaCrear(BaseModel):
    fecha_hora: datetime
    paciente_id: int
    doctor_id: int
    motivo_consulta: str
    diagnostico: Optional[str] = None

class CitaRespuesta(BaseModel):
    id: int
    fecha_hora: datetime
    paciente_id: int
    doctor_id: int
    motivo_consulta: str
    diagnostico: Optional[str] = None

    class Config:
        from_attributes = True