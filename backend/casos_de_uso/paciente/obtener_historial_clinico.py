from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.cita.repositorio_cita import RepositorioCita

class ObtenerHistorialClinico:

    def __init__(self, repositorio_paciente: RepositorioPaciente, repositorio_cita: RepositorioCita):
        self.repositorio_paciente = repositorio_paciente
        self.repositorio_cita = repositorio_cita

    def ejecutar(self, paciente_id: int):
        paciente = self.repositorio_paciente.obtener_por_id(paciente_id)

        if not paciente:
            return None

        citas = self.repositorio_cita.obtener_citas_por_paciente(paciente_id)

        return {
            "paciente": paciente,
            "citas": citas
        }