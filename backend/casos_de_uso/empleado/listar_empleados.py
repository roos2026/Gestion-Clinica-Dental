from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado

class ListarEmpleados:
    def __init__(self, repositorio: RepositorioEmpleado):
        self.repositorio = repositorio

    def ejecutar(self):
        return self.repositorio.listar()