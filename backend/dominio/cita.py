from datetime import datetime, timedelta
from enum import Enum

from dominio.empleado import Empleado
from dominio.paciente import Paciente
from dominio.tratamiento import Tratamiento


class EstadoCita(Enum):
    PROGRAMADA = "programada"
    CANCELADA = "cancelada"
    COMPLETADA = "completada"


class Cita:
    def __init__(
        self,
        fecha_inicio: datetime,
        paciente: Paciente,
        doctor: Empleado,
        tratamientos: list[Tratamiento]
    ):
        self.fecha_inicio = fecha_inicio
        self.paciente = paciente
        self.doctor = doctor
        self.tratamientos = tratamientos
        self.estado = EstadoCita.PROGRAMADA

        self._validar()

    # --------------------
    # VALIDACIONES
    # --------------------

    def _validar(self):
        self._validar_fecha()
        self._validar_doctor()
        self._validar_tratamientos()

    def _validar_fecha(self):
        if self.fecha_inicio < datetime.now():
            raise ValueError("La cita no puede ser en el pasado")

    def _validar_doctor(self):
        if self.doctor.rol != "doctor":
            raise ValueError("Solo un doctor puede atender una cita")

    def _validar_tratamientos(self):
        if not self.tratamientos:
            raise ValueError("La cita debe tener al menos un tratamiento")

    # --------------------
    # COMPORTAMIENTO
    # --------------------

    def duracion_total(self) -> int:
        return sum(t.duracion for t in self.tratamientos)

    def costo_total(self) -> float:
        return sum(t.costo for t in self.tratamientos)

    def fecha_fin(self) -> datetime:
        return self.fecha_inicio + timedelta(minutes=self.duracion_total())

    # --------------------
    # CAMBIOS DE ESTADO
    # --------------------

    def cancelar(self):
        if self.estado != EstadoCita.PROGRAMADA:
            raise ValueError("Solo se puede cancelar una cita programada")

        self.estado = EstadoCita.CANCELADA

    def completar(self):
        if self.estado != EstadoCita.PROGRAMADA:
            raise ValueError("Solo se puede completar una cita programada")

        self.estado = EstadoCita.COMPLETADA
