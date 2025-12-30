from casos_de_uso.cita.repositorio_cita import RepositorioCita

class ListarCitas:
    def __init__(self, repositorio: RepositorioCita):
        self.repositorio = repositorio

    def ejecutar(self):
        return self.repositorio.listar_todas()