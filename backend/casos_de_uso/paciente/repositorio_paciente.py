from abc import ABC, abstractmethod
from dominio.paciente import Paciente


class RepositorioPaciente(ABC):

    @abstractmethod
    def guardar(self, paciente: Paciente) -> None:
        pass

    @abstractmethod
    def obtener_por_id(self, paciente_id: int) -> Paciente | None:
        pass

    @abstractmethod
    def listar(self) -> list[Paciente]:
        pass

    @abstractmethod
    def eliminar(self, paciente_id: int) -> None:
        pass
