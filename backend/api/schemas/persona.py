from pydantic import BaseModel
from datetime import date

class PersonaCrear(BaseModel):
    nombre: str
    fecha_nacimiento: date
    genero: str
    email: str
    telefono: str
    direccion: str
    documento_tipo: str
    documento_numero: str

class PersonaRespuesta(BaseModel):
    id: int
    nombre: str
    fecha_nacimiento: date
    genero: str
    email: str
    telefono: str
    direccion: str
    documento_tipo: str
    documento_numero: str

    class Config:
        from_attributes = True