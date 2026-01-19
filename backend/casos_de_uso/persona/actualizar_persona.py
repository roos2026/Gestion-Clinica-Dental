from datetime import date
from casos_de_uso.persona.repositorio_persona import RepositorioPersona
from dominio.excepciones import PersonaNoEncontradaError

class ActualizarPersona:
    """
    Caso de uso para actualizar los datos de una persona existente.
    """

    def __init__(self, repo_persona: RepositorioPersona):
        self.repo_persona = repo_persona

    def ejecutar(self, persona_id: int, nombre: str, fecha_nacimiento: date, genero: str, email: str,
                  telefono: str, direccion: str, documento_tipo: str, documento_numero: str) -> None:
        
        # Buscamos la persona por ID para asegurarnos de que existe
        persona = self.repo_persona.obtener_por_id(persona_id)
        if not persona:
            raise PersonaNoEncontradaError(f"Persona con ID {persona_id} no encontrada.")

        # Actualizamos los atributos de la entidad
        persona.nombre = nombre
        persona.fecha_nacimiento = fecha_nacimiento
        persona.genero = genero
        persona.email = email
        persona.telefono = telefono
        persona.direccion = direccion
        persona.documento_tipo = documento_tipo
        persona.documento_numero = documento_numero

        # Validamos que los nuevos datos cumplan las reglas de negocio (ej. fecha nacimiento)
        persona._validar()

        # Guardamos los cambios en el repositorio
        self.repo_persona.guardar(persona)