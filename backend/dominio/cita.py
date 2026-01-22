from datetime import datetime
from dominio.doctor import Doctor
from dominio.paciente import Paciente
from dominio.excepciones import CitaEnPasadoError



class Cita:
    def __init__( self, id: int, paciente: Paciente, doctor: Doctor, fecha_hora: datetime,   motivo_consulta: str, diagnostico: str):
        self.id = id
        self.paciente = paciente
        self.doctor = doctor
        self.fecha_hora = fecha_hora
        self.motivo_consulta = motivo_consulta
        self.diagnostico = diagnostico 

        self._validar()
  

    def _validar(self):
        # La validación de fecha en el pasado solo debe aplicar al crear una nueva cita (cuando el id es None),
        # no al cargar una cita ya existente desde la base de datos.
        if self.id is None and self.fecha_hora < datetime.now():
            raise CitaEnPasadoError("La fecha y hora de la cita no puede ser en el pasado")
