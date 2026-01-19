# backend/casos_de_uso/usuario/eliminar_usuario.py
from casos_de_uso.usuario.repositorio_usuario import RepositorioUsuario
from dominio.excepciones import UsuarioNoEncontradoError

class EliminarUsuario:
    def __init__(self, repo_usuario: RepositorioUsuario):
        self.repo_usuario = repo_usuario

    def ejecutar(self, id: int) -> None:
        if not self.repo_usuario.obtener_por_id(id):
            raise UsuarioNoEncontradoError(f"Usuario con ID {id} no encontrado.")
        self.repo_usuario.eliminar(id)