from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento

class ListarCitaTratamientos:
    def __init__(self, repositorio: RepositorioCitaTratamiento):
        self.repositorio = repositorio

    def ejecutar(self):
        return self.repositorio.listar()