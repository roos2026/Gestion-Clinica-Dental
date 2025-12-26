from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente


class EliminarPaciente:

    def __init__(self, repositorio: RepositorioPaciente):
        self.repositorio = repositorio

    def ejecutar(self, paciente_id: int):
        self.repositorio.eliminar(paciente_id)
