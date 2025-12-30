from datetime import datetime, timedelta

from dominio.empleado import Empleado
from dominio.paciente import Paciente



class Cita:
    def __init__(
        self,
        fecha_inicio: datetime,
        paciente: Paciente,
        empleado: Empleado
    ):
        self.id = int 
        self.fecha_inicio = fecha_inicio
        self.paciente = paciente
        self.empleado = empleado

        self._validar()

    # --------------------
    # VALIDACIONES
    # --------------------

    def _validar(self):
        self._validar_fecha()
        self._validar_doctor()

    def _validar_fecha(self):
        if self.fecha_inicio < datetime.now():
            raise ValueError("La cita no puede ser en el pasado")

    def _validar_doctor(self):
        if self.empleado.rol.lower() != "doctor":
            raise ValueError("Solo un doctor puede atender una cita")


    # --------------------
    # COMPORTAMIENTO
    # --------------------

    def fecha_fin(self) -> datetime:
        return self.fecha_inicio + timedelta(hours=1)

    # --------------------
    # CAMBIOS DE ESTADO
    # --------------------

   