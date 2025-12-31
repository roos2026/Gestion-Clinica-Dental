from pydantic import BaseModel
from datetime import date


class PacienteCrear(BaseModel):
    nombre: str
    fecha_nacimiento: date
    telefono: str


class PacienteRespuesta(BaseModel):
    id: int
    nombre: str
    fecha_nacimiento: date
    telefono: str
 