from dominio.empleado import Empleado
from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado

class CrearEmpleado:

    def __init__(self, repositorio: RepositorioEmpleado):
          self.repositorio = repositorio

    def ejecutar(self, nombre: str, rol: str, salario: float, telefono: str):
        empleado = Empleado(
            id=None,
            nombre=nombre,
            rol=rol,
            salario=salario,
            telefono=telefono
        )
    
        self.repositorio.guardar(empleado)
    
        return empleado
