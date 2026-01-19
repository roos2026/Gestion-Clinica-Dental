from pydantic import BaseModel

class TratamientoCrear(BaseModel):
    nombre: str
    costo: float
    duracion: int

class TratamientoRespuesta(BaseModel):
    id: int
    nombre: str
    costo: float
    duracion: int

    class Config:
        from_attributes = True
