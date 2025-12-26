from abc import ABC, abstractmethod
from dominio.cita import Cita
from datetime import datetime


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
