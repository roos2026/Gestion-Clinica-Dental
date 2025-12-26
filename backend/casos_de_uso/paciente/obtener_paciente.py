from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente


class ObtenerPaciente:

    def __init__(self, repositorio: RepositorioPaciente):
        self.repositorio = repositorio

    def ejecutar(self, paciente_id: int):
        paciente = self.repositorio.obtener_por_id(paciente_id)

        if paciente is None:
            raise ValueError("Paciente no encontrado")

        return paciente
