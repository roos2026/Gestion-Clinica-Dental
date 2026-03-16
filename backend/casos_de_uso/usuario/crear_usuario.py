# backend/casos_de_uso/usuario/crear_usuario.py
from dominio.usuario import Usuario
from casos_de_uso.usuario.repositorio_usuario import RepositorioUsuario
from dominio.excepciones import UsuarioYaExisteError
from api.auth import encriptar_password

class CrearUsuario:
    def __init__(self, repo_usuario: RepositorioUsuario):
        self.repo_usuario = repo_usuario

    def ejecutar(self, username: str, password: str, rol: str) -> Usuario:

        password_encriptada = encriptar_password(password) # llamando encriptacion de la contrasena

        # Verificar si el usuario ya existe
        if self.repo_usuario.obtener_por_username(username):
            raise UsuarioYaExisteError(f"El usuario '{username}' ya existe.")
        
        # Crear la entidad (el ID se asigna en el repositorio al guardar)
        usuario = Usuario(id=None, username=username, password=password_encriptada, rol=rol)
        
        self.repo_usuario.guardar(usuario)
        return usuario