from abc import ABC, abstractmethod
from dominio.tratamiento import Tratamiento

class RepositorioTratamiento(ABC):

    @abstractmethod
    def guardar(self, tratamiento: Tratamiento) -> None:
        pass

    @abstractmethod
    def obtener_por_id(self, tratamiento_id: int) -> Tratamiento | None:
        pass

    @abstractmethod
    def listar(self) -> list[Tratamiento]:
        pass

    @abstractmethod
    def eliminar(self, tratamiento_id: int) -> None:
        pass