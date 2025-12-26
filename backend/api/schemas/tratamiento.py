from pydantic import BaseModel



class TratamientoCrear(BaseModel):
   
    nombre: str
    costo: float
    duracion: int
    
    


class TratamientoRespuesta(BaseModel):
    
    nombre: str
    costo: float
    duracion: int
