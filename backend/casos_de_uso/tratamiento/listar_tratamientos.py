from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento


class ListarTratamientos:

    def __init__(self, repositorio: RepositorioTratamiento):
        self.repositorio = repositorio

    def ejecutar(self):
        return self.repositorio.listar()
