from dominio.empleado import Empleado
from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado

class ActualizarEmpleado:

    def __init__(self, repositorio: RepositorioEmpleado):
        self.repositorio = repositorio

    def ejecutar(self, empleado_id: int, nombre, rol, salario, telefono):
        empleado = self.repositorio.obtener_por_id(empleado_id)

        if empleado is None:
            raise ValueError("Empleado no encontrado")
        
        empleado.nombre = nombre
        empleado.rol = rol
        empleado.salario = salario
        empleado.telefono = telefono

        empleado._validar()

        self.repositorio.guardar(empleado)
        
        return empleado