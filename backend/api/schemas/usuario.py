from pydantic import BaseModel

class UsuarioCrear(BaseModel):
    username: str
    password: str
    rol: str

class UsuarioRespuesta(BaseModel):
    id: int
    username: str
    rol: str

    class Config:
        from_attributes = True