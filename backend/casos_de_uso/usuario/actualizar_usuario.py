# backend/casos_de_uso/usuario/actualizar_usuario.py
from casos_de_uso.usuario.repositorio_usuario import RepositorioUsuario
from dominio.usuario import Usuario
from dominio.excepciones import UsuarioNoEncontradoError, UsuarioYaExisteError

class ActualizarUsuario:
    def __init__(self, repo_usuario: RepositorioUsuario):
        self.repo_usuario = repo_usuario

    def ejecutar(self, id: int, username: str = None, password: str = None, rol: str = None) -> Usuario:
        usuario = self.repo_usuario.obtener_por_id(id)
        if not usuario:
            raise UsuarioNoEncontradoError(f"Usuario con ID {id} no encontrado.")

        if username and username != usuario.username:
            if self.repo_usuario.obtener_por_username(username):
                raise UsuarioYaExisteError(f"El nombre de usuario '{username}' ya está en uso.")
            usuario.username = username

        if password:
            usuario.password = password
        
        if rol:
            usuario.rol = rol

        self.repo_usuario.guardar(usuario)
        return usuario