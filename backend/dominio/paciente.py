from datetime import date
from dominio.persona import Persona
from dominio.excepciones import ValorInvalidoError, FechaInvalidaError


class Paciente:
    def __init__(self, id: int, persona: Persona, numero_historial_clinico: str, fecha_registro: date,
                 observaciones: str):
        self.id = id
        self.persona = persona
        self.numero_historial_clinico = numero_historial_clinico
        self.fecha_registro = fecha_registro
        self.observaciones = observaciones

        self._validar()

    def _validar(self):
        if not self.numero_historial_clinico:
            raise ValorInvalidoError("El numero de historial clinico es obligatorio")
        
        if self.fecha_registro > date.today():
            raise FechaInvalidaError("La fecha de registro no puede ser futura")