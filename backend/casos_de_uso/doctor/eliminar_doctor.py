from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor
from dominio.excepciones import DoctorNoEncontradoError

class EliminarDoctor:

    def __init__(self, repo_doctor: RepositorioDoctor):
        self.repo_doctor = repo_doctor

    def ejecutar(self, doctor_id: int) -> None:
        doctor = self.repo_doctor.obtener_por_id(doctor_id)
        if not doctor:
            raise DoctorNoEncontradoError(f"Doctor con ID {doctor_id} no encontrado.")
        
        self.repo_doctor.eliminar(doctor_id)