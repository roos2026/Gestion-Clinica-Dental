from casos_de_uso.usuario.repositorio_usuario import RepositorioUsuario
from dominio.usuario import Usuario
from dominio.excepciones import CredencialesInvalidasError

class AutenticarUsuario:
    def __init__(self, repo_usuario: RepositorioUsuario):
        self.repo_usuario = repo_usuario

    def ejecutar(self, username: str, password: str) -> Usuario:
        usuario = self.repo_usuario.obtener_por_username(username)
        
        # Verificación simple (texto plano) según lo solicitado
        if not usuario or usuario.password != password:
            raise CredencialesInvalidasError("Usuario o contraseña incorrectos")
            
        return usuario