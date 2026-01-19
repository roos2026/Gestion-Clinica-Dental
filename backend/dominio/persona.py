from datetime import date
from dominio.excepciones import FechaInvalidaError

class Persona:
    def __init__(self, id: int, nombre: str, fecha_nacimiento: date, genero: str, email: str,
                  telefono: str, direccion: str, documento_tipo: str, documento_numero: str):
        self.id = id
        self.nombre = nombre
        self.fecha_nacimiento = fecha_nacimiento
        self.genero = genero
        self.email = email
        self.telefono = telefono
        self.direccion = direccion
        self.documento_tipo = documento_tipo
        self.documento_numero = documento_numero

        self._validar()
        
    def _validar(self):
        if self.fecha_nacimiento > date.today():
            raise FechaInvalidaError("La fecha de nacimiento no puede ser futura")

        
     