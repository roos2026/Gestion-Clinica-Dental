from pydantic import BaseModel

class CitaTratamientoCrear(BaseModel):
    cita_id: int
    tratamiento_id: int

class CitaTratamientoRespuesta(BaseModel):
    id: int
    cita_id: int
    tratamiento_id: int

    class Config:
        from_attributes = True