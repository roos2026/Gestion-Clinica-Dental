from datetime import datetime
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor
from dominio.cita import Cita
from dominio.excepciones import (
    PacienteNoEncontradoError,
    DoctorNoEncontradoError,
    CitaSolapadaError,
    CitaEnPasadoError
)

class CrearCita:
    """
    Caso de uso para agendar una nueva cita médica.
    """

    def __init__(self, repo_cita: RepositorioCita, repo_paciente: RepositorioPaciente, repo_doctor: RepositorioDoctor):
        self.repo_cita = repo_cita
        self.repo_paciente = repo_paciente
        self.repo_doctor = repo_doctor

    def ejecutar(self, fecha_hora: datetime, paciente_id: int, doctor_id: int, motivo_consulta: str, diagnostico: str = "") -> Cita:
        # Validar que la fecha no sea en el pasado
        if fecha_hora < datetime.now():
            raise CitaEnPasadoError("La fecha de la cita no puede ser en el pasado.")

        # Verificar existencia del paciente
        paciente = self.repo_paciente.obtener_por_id(paciente_id)
        if not paciente:
            raise PacienteNoEncontradoError(f"Paciente con ID {paciente_id} no encontrado.")

        # Verificar existencia del doctor
        doctor = self.repo_doctor.obtener_por_id(doctor_id)
        if not doctor:
            raise DoctorNoEncontradoError(f"Doctor con ID {doctor_id} no encontrado.")

        # Verificar disponibilidad del doctor (regla de negocio: no solapamiento)
        citas_doctor = self.repo_cita.obtener_citas_del_doctor(doctor_id)
        for c in citas_doctor:
            if c.fecha_hora == fecha_hora:
                raise CitaSolapadaError("El doctor ya tiene una cita programada en ese horario.")

        # Crear la entidad Cita
        cita = Cita(id=None, paciente=paciente, doctor=doctor, fecha_hora=fecha_hora, motivo_consulta=motivo_consulta, diagnostico=diagnostico)

        # Guardar en repositorio
        self.repo_cita.guardar(cita)
        
        return cita