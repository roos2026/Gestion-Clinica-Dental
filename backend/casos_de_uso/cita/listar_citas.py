from casos_de_uso.cita.repositorio_cita import RepositorioCita
from dominio.cita import Cita

class ListarCitas:
    """
    Caso de uso para listar todas las citas agendadas.
    """

    def __init__(self, repo_cita: RepositorioCita):
        self.repo_cita = repo_cita

    def ejecutar(self) -> list[Cita]:
        return self.repo_cita.listar()