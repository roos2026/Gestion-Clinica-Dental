""" Qué debe contener (concepto)

Datos que entran por HTTP

Datos que salen por HTTP

Qué NO debe contener

reglas

lógica

imports del dominio """

from pydantic import BaseModel
from datetime import datetime



class CitaCrear(BaseModel):
    fecha_inicio: datetime
    paciente_id: int
    empleado_id: int
    
class CitaRespuesta(BaseModel):
    id: int 
    fecha_inicio: datetime
    paciente_id: int
    empleado_id: int
    estado: str