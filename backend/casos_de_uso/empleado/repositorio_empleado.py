from abc import ABC, abstractmethod
from dominio.empleado import Empleado

class RepositorioEmpleado(ABC):

    @abstractmethod
    def guardar(self, empleado: Empleado) -> None:
        pass

    @abstractmethod
    def obtener_por_id(self, empleado_id: int) -> Empleado | None:
        pass

    @abstractmethod
    def listar(self) -> list[Empleado]:
        pass

    @abstractmethod
    def eliminar(self, empleado_id: int) -> None:
        pass