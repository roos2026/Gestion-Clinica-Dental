from abc import ABC, abstractmethod
from dominio.cita import Cita



class RepositorioCita(ABC):

    @abstractmethod
    def guardar(self, cita: Cita) -> None:
        pass

    @abstractmethod
    def listar(self) -> list[Cita]:
        pass

    @abstractmethod
    def obtener_citas_del_doctor(self, doctor_id: int) -> list[Cita]:
        pass

    @abstractmethod
    def obtener_por_id(self, id: int) -> Cita | None:
        pass

    @abstractmethod
    def eliminar(self, id: int) -> None:
        pass
    