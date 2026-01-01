from dominio.paciente import Paciente
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from datetime import date

class CrearPaciente:

    def __init__(self, repositorio: RepositorioPaciente):
        self.repositorio = repositorio

    def ejecutar(self, nombre: str, fecha_nacimiento: date, telefono: str):
        paciente = Paciente(
            id=None,
            nombre=nombre,
            fecha_nacimiento=fecha_nacimiento,
            telefono=telefono
        )

        self.repositorio.guardar(paciente)

        return paciente
