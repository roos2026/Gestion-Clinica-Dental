from datetime import date
from dominio.persona import Persona
from casos_de_uso.persona.repositorio_persona import RepositorioPersona

class CrearPersona:
    """
    Caso de uso para registrar una nueva persona en el sistema.
    """

    def __init__(self, repo_persona: RepositorioPersona):
        # Inyectamos la dependencia del repositorio de personas para poder guardar los datos.
        self.repo_persona = repo_persona

    def ejecutar(self, nombre: str, fecha_nacimiento: date, genero: str, email: str,
                  telefono: str, direccion: str, documento_tipo: str, documento_numero: str) -> Persona:
        
        # Creamos una nueva instancia de la entidad de dominio Persona.
        # Inicializamos el ID como None, ya que la base de datos se encargará de asignarlo.
        persona = Persona(
            id=None,
            nombre=nombre,
            fecha_nacimiento=fecha_nacimiento,
            genero=genero,
            email=email,
            telefono=telefono,
            direccion=direccion,
            documento_tipo=documento_tipo,
            documento_numero=documento_numero,  
        )

        # Delegamos al repositorio la tarea de persistir la nueva persona.
        self.repo_persona.guardar(persona)

        # Retornamos la entidad creada, que ahora debería tener su ID asignado (dependiendo de la implementación del repo).
        return persona
    
   