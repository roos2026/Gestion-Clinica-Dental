# backend/casos_de_uso/usuario/repositorio_usuario.py
from abc import ABC, abstractmethod
from typing import List, Optional
from dominio.usuario import Usuario

class RepositorioUsuario(ABC):
    @abstractmethod
    def guardar(self, usuario: Usuario) -> None:
        """Guarda un usuario (crear o actualizar)."""
        pass

    @abstractmethod
    def obtener_por_id(self, id: int) -> Optional[Usuario]:
        """Obtiene un usuario por su ID."""
        pass

    @abstractmethod
    def obtener_por_username(self, username: str) -> Optional[Usuario]:
        """Obtiene un usuario por su nombre de usuario."""
        pass

    @abstractmethod
    def listar(self) -> List[Usuario]:
        """Lista todos los usuarios."""
        pass

    @abstractmethod
    def eliminar(self, id: int) -> None:
        """Elimina un usuario por su ID."""
        pass