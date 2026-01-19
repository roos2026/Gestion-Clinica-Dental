from abc import ABC, abstractmethod
from dominio.persona import Persona


class RepositorioPersona(ABC):

    @abstractmethod
    def obtener_por_id(self, persona_id: int) -> Persona | None:
        pass

    @abstractmethod
    def guardar(self, persona: Persona) -> None:
        pass
    
    @abstractmethod
    def listar(self) -> list[Persona]:
        pass
    
    @abstractmethod
    def eliminar(self, persona_id: int) -> None:
        pass

    