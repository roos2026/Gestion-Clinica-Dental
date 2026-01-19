# backend/casos_de_uso/usuario/listar_usuarios.py
from typing import List
from dominio.usuario import Usuario
from casos_de_uso.usuario.repositorio_usuario import RepositorioUsuario

class ListarUsuarios:
    def __init__(self, repo_usuario: RepositorioUsuario):
        self.repo_usuario = repo_usuario

    def ejecutar(self) -> List[Usuario]:
        return self.repo_usuario.listar()