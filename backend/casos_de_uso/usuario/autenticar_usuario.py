from casos_de_uso.usuario.repositorio_usuario import RepositorioUsuario
from dominio.usuario import Usuario
from dominio.excepciones import CredencialesInvalidasError
from api.auth import verificar_password

class AutenticarUsuario:
    def __init__(self, repo_usuario: RepositorioUsuario):
        self.repo_usuario = repo_usuario

    def ejecutar(self, username: str, password: str) -> Usuario:
        usuario = self.repo_usuario.obtener_por_username(username)
        
        # Verificación simple (texto plano) según lo solicitado
        if not verificar_password(password, usuario.password):
            raise CredencialesInvalidasError("Usuario o contraseña incorrectos")
            
        return usuario
    
       