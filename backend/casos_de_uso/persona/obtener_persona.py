from casos_de_uso.persona.repositorio_persona import RepositorioPersona
from dominio.persona import Persona

class ObtenerPersona:
    """
    Caso de uso para recuperar la información de una persona existente por su ID.
    """

    def __init__(self, repo_persona: RepositorioPersona):
        # Inyectamos el repositorio de personas para acceder a la capa de datos
        self.repo_persona = repo_persona

    def ejecutar(self, persona_id: int) -> Persona | None:
        # Delegamos al repositorio la búsqueda de la persona por su ID único
        return self.repo_persona.obtener_por_id(persona_id)