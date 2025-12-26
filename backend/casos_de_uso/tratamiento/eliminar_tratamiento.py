from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento

class EliminarTratamiento:

    def __init__(self, repositorio: RepositorioTratamiento):
        self.repositorio = repositorio

    def ejecutar(self, id_tratamiento: int) -> None:
        self.repositorio.eliminar(id_tratamiento)

        