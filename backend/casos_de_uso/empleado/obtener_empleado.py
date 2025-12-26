from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado

class ObtenerEmpleado:

    def __init__(self, repositorio: RepositorioEmpleado):
        self.repositorio = repositorio

    def ejecutar(self, empleado_id: int):
        empleado_id = self.repositorio.obtener_por_id(empleado_id)

        if empleado_id is None:
            raise ValueError("Empleado no encontrado")
        
        return empleado_id