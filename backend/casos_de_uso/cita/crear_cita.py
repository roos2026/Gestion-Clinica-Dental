from datetime import datetime

from dominio.cita import Cita
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado


class CrearCita:

    def __init__(
        self,
        repo_cita: RepositorioCita,
        repo_paciente: RepositorioPaciente,
        repo_empleado: RepositorioEmpleado
    ):
        self.repo_cita = repo_cita
        self.repo_paciente = repo_paciente
        self.repo_empleado = repo_empleado

    def ejecutar(
        self,
        fecha_inicio: datetime,
        paciente_id: int,
        doctor_id: int
    ):
        paciente = self.repo_paciente.obtener_por_id(paciente_id)
        doctor = self.repo_empleado.obtener_por_id(doctor_id)

        if paciente is None:
            raise ValueError("Paciente no encontrado")

        if doctor is None:
            raise ValueError("Doctor no encontrado")

        cita = Cita(
            fecha_inicio=fecha_inicio,
            paciente=paciente,
            empleado=doctor
        )

        # ⚠️ Solapamiento (regla de agenda)
        citas_empleado = self.repo_cita.obtener_citas_del_doctor(doctor_id)
        for c in citas_empleado:
            if cita.fecha_inicio < c.fecha_fin() and c.fecha_inicio < cita.fecha_fin():
                raise ValueError("El empleado ya tiene una cita en ese horario")
        self.repo_cita.guardar(cita)

        return cita
