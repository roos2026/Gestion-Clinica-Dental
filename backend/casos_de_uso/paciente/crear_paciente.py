from dominio.paciente import Paciente
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from datetime import date

class CrearPaciente:

    def __init__(self, repositorio: RepositorioPaciente):
        self.repositorio = repositorio

    def ejecutar(self, persona_id: int, numero_historial_clinico: str, fecha_registro: date, telefono: str, observaciones: str):
        paciente = Paciente(
            id=None,
            persona_id=persona_id,
            numero_historial_clinico=None,
            fecha_registro=fecha_registro,
            telefono=telefono,
            observaciones=None,
        )

        self.repositorio.guardar(paciente)

        return paciente
