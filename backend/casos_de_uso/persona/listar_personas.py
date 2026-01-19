from casos_de_uso.persona.repositorio_persona import RepositorioPersona
from dominio.persona import Persona

class ListarPersonas:
    """
    Caso de uso para listar todas las personas registradas en el sistema.
    """

    def __init__(self, repo_persona: RepositorioPersona):
        self.repo_persona = repo_persona

    def ejecutar(self) -> list[Persona]:
        # Delegamos al repositorio la tarea de obtener todas las personas
        return self.repo_persona.listar()