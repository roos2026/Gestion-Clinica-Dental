from pydantic import BaseModel

class CitaTratamientoCrear(BaseModel):
    cita_id: int
    tratamiento_id: int

class CitaTratamientoRespuesta(BaseModel):
    cita_id: int
    tratamiento_id: int