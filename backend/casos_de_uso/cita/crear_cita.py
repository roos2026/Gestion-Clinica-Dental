from datetime import datetime
from dominio.cita import Cita
from dominio.excepciones import (
    PacienteNoEncontradoError,
    EmpleadoNoEncontradoError,
    CitaEnPasadoError,
    CitaSolapadaError
)
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado


class CrearCita:
    def __init__(self, repo_cita: RepositorioCita, repo_paciente: RepositorioPaciente, repo_empleado: RepositorioEmpleado):
        self.repo_cita = repo_cita
        self.repo_paciente = repo_paciente
        self.repo_empleado = repo_empleado

    def ejecutar(self, fecha_inicio: datetime, paciente_id: int, empleado_id: int) -> Cita:
        paciente = self.repo_paciente.obtener_por_id(paciente_id)
        if not paciente:
            raise PacienteNoEncontradoError(f"Paciente con ID {paciente_id} no encontrado.")

        empleado = self.repo_empleado.obtener_por_id(empleado_id)
        if not empleado:
            raise EmpleadoNoEncontradoError(f"Empleado con ID {empleado_id} no encontrado.")

        if fecha_inicio < datetime.now():
            raise CitaEnPasadoError("No se pueden crear citas en el pasado")

        cita = Cita(id=None, fecha_inicio=fecha_inicio, paciente=paciente, empleado=empleado, estado="activa")

        # Validar solapamiento
        citas_empleado = self.repo_cita.obtener_citas_del_doctor(empleado_id)
        for c in citas_empleado:
            if cita.fecha_inicio < c.fecha_fin() and c.fecha_inicio < cita.fecha_fin():
                raise CitaSolapadaError("El empleado ya tiene una cita en ese horario")

        self.repo_cita.guardar(cita)
        return cita