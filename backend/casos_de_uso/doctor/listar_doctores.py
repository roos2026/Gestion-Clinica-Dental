from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor
from dominio.doctor import Doctor

class ListarDoctores:

    def __init__(self, repo_doctor: RepositorioDoctor):
        self.repo_doctor = repo_doctor

    def ejecutar(self) -> list[Doctor]:
        return self.repo_doctor.listar()