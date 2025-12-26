from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente


class ListarPacientes:

    def __init__(self, repositorio: RepositorioPaciente):
        self.repositorio = repositorio

    def ejecutar(self):
        return self.repositorio.listar()
