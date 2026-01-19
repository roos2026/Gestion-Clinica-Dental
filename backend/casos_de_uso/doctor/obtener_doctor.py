from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor
from dominio.doctor import Doctor

class ObtenerDoctor:
    """
    Caso de uso para recuperar la información de un doctor existente.
    """

    def __init__(self, repo_doctor: RepositorioDoctor):
        # Inyectamos el repositorio de doctores para acceder a la capa de datos
        self.repo_doctor = repo_doctor

    def ejecutar(self, doctor_id: int) -> Doctor | None:
        # Delegamos al repositorio la búsqueda del doctor por su ID único
        return self.repo_doctor.obtener_por_id(doctor_id)