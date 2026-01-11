from datetime import datetime
from dominio.excepciones import (
    CitaNoEncontradaError,
    PacienteNoEncontradoError,
    EmpleadoNoEncontradoError
)
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado

class ActualizarCita:
    def __init__(self, repo_cita: RepositorioCita, repo_paciente: RepositorioPaciente, repo_empleado: RepositorioEmpleado):
        self.repo_cita = repo_cita
        self.repo_paciente = repo_paciente
        self.repo_empleado = repo_empleado


    def ejecutar(self, id: int, fecha_inicio: datetime, paciente_id: int, empleado_id: int, estado: str = None):
        cita = self.repo_cita.obtener_por_id(id)
        if not cita:
            raise CitaNoEncontradaError(f"Cita con id {id} no existe")

        if cita.paciente.id != paciente_id:
            paciente = self.repo_paciente.obtener_por_id(paciente_id)
            if not paciente:
                raise PacienteNoEncontradoError(f"Paciente con ID {paciente_id} no encontrado")
            cita.paciente = paciente

        if cita.empleado.id != empleado_id:
            empleado = self.repo_empleado.obtener_por_id(empleado_id)
            if not empleado:
                raise EmpleadoNoEncontradoError(f"Empleado con ID {empleado_id} no encontrado")
            cita.empleado = empleado

        cita.fecha_inicio = fecha_inicio
        
        if estado:
            cita.estado = estado
        
        self.repo_cita.guardar(cita)
        return cita