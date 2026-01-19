from datetime import datetime
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor
from dominio.excepciones import (
    CitaNoEncontradaError,
    PacienteNoEncontradoError,
    DoctorNoEncontradoError,
    CitaSolapadaError,
    CitaEnPasadoError
)

class ActualizarCita:
    """
    Caso de uso para actualizar una cita existente.
    """

    def __init__(self, repo_cita: RepositorioCita, repo_paciente: RepositorioPaciente, repo_doctor: RepositorioDoctor):
        self.repo_cita = repo_cita
        self.repo_paciente = repo_paciente
        self.repo_doctor = repo_doctor

    def ejecutar(self, id: int, fecha_hora: datetime, paciente_id: int, doctor_id: int, motivo_consulta: str, diagnostico: str, estado: str = None) -> None:
        # 1. Obtener la cita a actualizar
        cita = self.repo_cita.obtener_por_id(id)
        if not cita:
            raise CitaNoEncontradaError(f"Cita con ID {id} no encontrada.")

        # 2. Validar fecha (si ha cambiado)
        if fecha_hora != cita.fecha_hora and fecha_hora < datetime.now():
            raise CitaEnPasadoError("La nueva fecha de la cita no puede ser en el pasado.")

        # 3. Validar Paciente (si ha cambiado)
        if paciente_id != cita.paciente.id:
            paciente = self.repo_paciente.obtener_por_id(paciente_id)
            if not paciente:
                raise PacienteNoEncontradoError(f"Paciente con ID {paciente_id} no encontrado.")
            cita.paciente = paciente

        # 4. Validar Doctor (si ha cambiado)
        if doctor_id != cita.doctor.id:
            doctor = self.repo_doctor.obtener_por_id(doctor_id)
            if not doctor:
                raise DoctorNoEncontradoError(f"Doctor con ID {doctor_id} no encontrado.")
            cita.doctor = doctor
        
        # 5. Validar Solapamiento (si cambió fecha o doctor)
        if fecha_hora != cita.fecha_hora or doctor_id != cita.doctor.id:
            citas_doctor = self.repo_cita.obtener_citas_del_doctor(doctor_id)
            for c in citas_doctor:
                # Verificamos conflicto con otras citas (excluyendo la propia cita que estamos editando)
                if c.id != id and c.fecha_hora == fecha_hora:
                    raise CitaSolapadaError("El doctor ya tiene una cita programada en ese horario.")

        # 6. Actualizar campos y guardar
        cita.fecha_hora = fecha_hora
        cita.motivo_consulta = motivo_consulta
        cita.diagnostico = diagnostico
        if estado:
            cita.estado = estado

        self.repo_cita.guardar(cita)