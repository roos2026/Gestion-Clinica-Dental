from typing import Optional
from dominio.paciente import Paciente
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from dominio.excepciones import PacienteNoEncontradoError


class ActualizarPaciente:

    def __init__(self, repositorio: RepositorioPaciente):
        self.repositorio = repositorio

    def ejecutar(self, paciente_id: int, observaciones: Optional[str]):
        paciente = self.repositorio.obtener_por_id(paciente_id)

        if paciente is None:
            raise PacienteNoEncontradoError(f"Paciente con id {paciente_id} no encontrado")

        paciente.observaciones = observaciones

        self.repositorio.guardar(paciente)

        return paciente
