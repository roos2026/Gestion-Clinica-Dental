# backend/casos_de_uso/usuario/obtener_usuario.py
from typing import Optional
from dominio.usuario import Usuario
from casos_de_uso.usuario.repositorio_usuario import RepositorioUsuario

class ObtenerUsuario:
    def __init__(self, repo_usuario: RepositorioUsuario):
        self.repo_usuario = repo_usuario

    def ejecutar(self, id: int) -> Optional[Usuario]:
        return self.repo_usuario.obtener_por_id(id)