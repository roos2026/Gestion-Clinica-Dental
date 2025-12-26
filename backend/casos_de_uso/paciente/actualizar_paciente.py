from dominio.paciente import Paciente
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente


class ActualizarPaciente:

    def __init__(self, repositorio: RepositorioPaciente):
        self.repositorio = repositorio

    def ejecutar(self, paciente_id: int, nombre, fecha_nacimiento, telefono):
        paciente = self.repositorio.obtener_por_id(paciente_id)

        if paciente is None:
            raise ValueError("Paciente no encontrado")

        paciente.nombre = nombre
        paciente.fecha_nacimiento = fecha_nacimiento
        paciente.telefono = telefono

        paciente._validar()

        self.repositorio.guardar(paciente)

        return paciente
