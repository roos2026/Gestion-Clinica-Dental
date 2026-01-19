from abc import ABC, abstractmethod
from typing import List, Optional
from dominio.doctor import Doctor

class RepositorioDoctor(ABC):
    @abstractmethod
    def guardar(self, doctor: Doctor) -> None:
        """Guarda un doctor (crear o actualizar)."""
        pass

    @abstractmethod
    def obtener_por_id(self, id: int) -> Optional[Doctor]:
        """Obtiene un doctor por su ID."""
        pass

    @abstractmethod
    def listar(self) -> List[Doctor]:
        """Lista todos los doctores."""
        pass

    @abstractmethod
    def eliminar(self, id: int) -> None:
        """Elimina un doctor por su ID."""
        pass
