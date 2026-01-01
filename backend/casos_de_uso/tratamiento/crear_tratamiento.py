from dominio.tratamiento import Tratamiento
from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento

class CrearTratamiento:
    def __init__(self, repositorio : RepositorioTratamiento):
        self.repositorio = repositorio

    def ejecutar(self, nombre: str, duracion: int, costo: float):
        tratamiento = Tratamiento(
            id=None,
            nombre=nombre,
            duracion=duracion,
            costo=costo
        )

        self.repositorio.guardar(tratamiento)

        return tratamiento