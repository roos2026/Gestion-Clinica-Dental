from abc import ABC, abstractmethod
from dominio.cita_tratamiento import CitaTratamiento



class RepositorioCitaTratamiento(ABC):

    @abstractmethod
    def guardar(self, citatratamiento: CitaTratamiento) -> None:
        pass

    @abstractmethod
    def listar(self) -> list[CitaTratamiento]:
        pass

    @abstractmethod
    def obtener_por_id(self, id: int) -> CitaTratamiento:
        pass

    @abstractmethod
    def obtener_citas(self, cita_id: int) -> list[CitaTratamiento]:
        pass

    @abstractmethod
    def obtener_tratamientos(self, tratamiento_id: int) -> list[CitaTratamiento]:
        pass

    @abstractmethod
    def eliminar(self, id: int) -> None:
        pass