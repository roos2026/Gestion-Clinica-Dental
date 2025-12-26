""" Qué debe contener (concepto)

Datos que entran por HTTP

Datos que salen por HTTP

Qué NO debe contener

reglas

lógica

imports del dominio """

from pydantic import BaseModel
from datetime import datetime
from typing import List


class CitaCrear(BaseModel):
    
    fecha_inicio: datetime
    paciente_id: int
    doctor_id: int
    tratamientos_ids: List[int]

class CitaRespuesta(BaseModel):
    
    fecha_inicio: datetime
    estado: str

    paciente_id: int
    doctor_id: int
    tratamientos_ids: List[int]
