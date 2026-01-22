from dominio.paciente import Paciente
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from datetime import date
from typing import Optional

class PersonaReferencia:
    def __init__(self, id: int):
        self.id = id

class CrearPaciente:

    def __init__(self, repositorio: RepositorioPaciente):
        self.repositorio = repositorio

    def ejecutar(self, persona_id: int, numero_historial_clinico: Optional[str], fecha_registro: date, observaciones: Optional[str]):
        paciente = Paciente(
            id=None,
            persona=PersonaReferencia(id=persona_id),
            numero_historial_clinico=numero_historial_clinico,
            fecha_registro=fecha_registro,
            observaciones=observaciones,
        )
        # Asignamos persona_id explícitamente para que el repositorio lo pueda usar
        paciente.persona_id = persona_id

        self.repositorio.guardar(paciente)

        return paciente
