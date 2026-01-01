class Empleado:
    def __init__(self, id: int, nombre: str, rol: str, salario: float, telefono: str):
        self.id = id
        self.nombre = nombre
        self.rol = rol
        self.salario = salario
        self.telefono = telefono

        self._validar()

    def _validar(self):
        if not self.nombre:
            raise ValueError("El nombre del empleado es obligatorio")
        
        if self.salario < 0:
            raise ValueError("El salario no puede ser negativo")
        
        if not self.telefono:
            raise ValueError("El telefono es obligatorio")
        
    def es_personal_medico(self) -> bool:
        return self.rol.lower() in ["doctor", "asistente"]