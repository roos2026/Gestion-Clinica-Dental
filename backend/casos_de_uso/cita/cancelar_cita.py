from dominio.excepciones import CitaNoEncontradaError
from casos_de_uso.cita.repositorio_cita import RepositorioCita

class CancelarCita:
    def __init__(self, repositorio: RepositorioCita):
        self.repositorio = repositorio

    def ejecutar(self, cita_id: int):
        cita = self.repositorio.obtener_por_id(cita_id)
        if cita is None:
            raise CitaNoEncontradaError(f"Cita con id {cita_id} no existe")

        cita.cancelar()
        self.repositorio.guardar(cita)