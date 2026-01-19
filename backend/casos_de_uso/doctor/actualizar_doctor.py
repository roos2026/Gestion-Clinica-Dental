from dominio.doctor import Doctor
from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor
from dominio.excepciones import DoctorNoEncontradoError
from datetime import date


class ActualizarDoctor:

    def __init__(self, repo_doctor: RepositorioDoctor):
        self.repo_doctor = repo_doctor

    def ejecutar(self, doctor_id: int, especialidad: str, licencia_medica: str, fecha_ingreso: date) -> Doctor:
        # 1. Obtener el doctor existente
        doctor = self.repo_doctor.obtener_por_id(doctor_id)
        if not doctor:
            raise DoctorNoEncontradoError(f"Doctor con ID {doctor_id} no encontrado.")

        # 3. Actualizar los demás atributos del doctor
        doctor.especialidad = especialidad
        doctor.licencia_medica = licencia_medica
        doctor.fecha_ingreso = fecha_ingreso

        # 4. Re-validar la entidad de dominio con los nuevos datos
        doctor._validar()

        # 5. Guardar los cambios y devolver la entidad actualizada
        self.repo_doctor.guardar(doctor)
        return doctor
