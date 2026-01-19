from casos_de_uso.persona.repositorio_persona import RepositorioPersona
from dominio.excepciones import PersonaNoEncontradaError

class EliminarPersona:
    """
    Caso de uso para eliminar una persona del sistema.
    """

    def __init__(self, repo_persona: RepositorioPersona):
        self.repo_persona = repo_persona

    def ejecutar(self, persona_id: int) -> None:
        # Verificamos si la persona existe antes de intentar eliminarla
        persona = self.repo_persona.obtener_por_id(persona_id)
        if not persona:
            raise PersonaNoEncontradaError(f"Persona con ID {persona_id} no encontrada.")
        
        self.repo_persona.eliminar(persona_id)