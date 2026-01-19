from dominio.excepciones import ValorInvalidoError

class Usuario:
    def __init__(self, id: int, username: str, password: str, rol: str):
        self.id = id
        self.username = username
        self.password = password
        self.rol = rol
    

        self._validar()

    def _validar(self):
        if not self.username:
            raise ValorInvalidoError("El nombre de usuario es obligatorio")
        
        if not self.password:
            raise ValorInvalidoError("La contraseña es obligatoria")
        
        if not self.rol:
            raise ValorInvalidoError("El rol es obligatorio")