from datetime import datetime

from dominio.cita import Cita
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado
from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento


class CrearCita:

    def __init__(
        self,
        repo_cita: RepositorioCita,
        repo_paciente: RepositorioPaciente,
        repo_empleado: RepositorioEmpleado,
        repo_tratamiento: RepositorioTratamiento
    ):
        self.repo_cita = repo_cita
        self.repo_paciente = repo_paciente
        self.repo_empleado = repo_empleado
        self.repo_tratamiento = repo_tratamiento

    def ejecutar(
        self,
        fecha_inicio: datetime,
        paciente_id: int,
        doctor_id: int,
        tratamientos_ids: list[int]
    ):
        paciente = self.repo_paciente.obtener_por_id(paciente_id)
        doctor = self.repo_empleado.obtener_por_id(doctor_id)

        if paciente is None:
            raise ValueError("Paciente no encontrado")

        if doctor is None:
            raise ValueError("Doctor no encontrado")

        tratamientos = [
            self.repo_tratamiento.obtener_por_id(t_id)
            for t_id in tratamientos_ids
        ]

        if any(t is None for t in tratamientos):
            raise ValueError("Tratamiento inválido")

        # ⚠️ Solapamiento (regla de agenda)
        citas_doctor = self.repo_cita.obtener_citas_del_doctor(doctor_id)

        for cita in citas_doctor:
            if fecha_inicio < cita.fecha_fin() and cita.fecha_inicio < fecha_inicio:
                raise ValueError("El doctor ya tiene una cita en ese horario")

        cita = Cita(
            fecha_inicio=fecha_inicio,
            paciente=paciente,
            doctor=doctor,
            tratamientos=tratamientos
        )

        self.repo_cita.guardar(cita)

        return cita
