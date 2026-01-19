from datetime import date
from dominio.persona import Persona
from dominio.excepciones import ValorInvalidoError, FechaInvalidaError

class Doctor:
    def __init__(self, id: int, persona: Persona, especialidad: str, licencia_medica: str, fecha_ingreso: date):
        self.id = id
        self.persona = persona
        self.especialidad = especialidad
        self.licencia_medica = licencia_medica
        self.fecha_ingreso = fecha_ingreso

        self._validar()

    def _validar(self):
        if not self.licencia_medica:
            raise ValorInvalidoError("La licencia medica es obligatoria")
        
        if self.fecha_ingreso > date.today():
            raise FechaInvalidaError("La fecha de ingreso no puede ser futura")

    

 