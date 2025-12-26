from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado

class EliminarEmpleado:
    def __init__(self, repositorio: RepositorioEmpleado):
        self.repositorio = repositorio

    def ejecutar(self, empleado_id: int):
        self.repositorio.eliminar(empleado_id)