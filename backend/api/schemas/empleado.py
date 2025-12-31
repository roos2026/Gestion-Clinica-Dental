from pydantic import BaseModel



class EmpleadoCrear(BaseModel):
    nombre: str
    rol: str
    salario: float
    telefono: str


class EmpleadoRespuesta(BaseModel):
    id: int
    nombre: str
    rol: str
    salario: float
    telefono: str

    