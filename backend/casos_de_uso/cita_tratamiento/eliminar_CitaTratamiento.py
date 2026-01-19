from dominio.excepciones import CitaTratamientoNoEncontradoError
from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento

class CancelarCitaTratamiento:
    def __init__(self, repositorio: RepositorioCitaTratamiento):
        self.repositorio = repositorio

    def ejecutar(self, id: int):
        cita_tratamiento = self.repositorio.obtener_por_id(id)
        if cita_tratamiento is None:
            raise CitaTratamientoNoEncontradoError(f"El tratamiento asignado con id {id} no existe")

        self.repositorio.eliminar(id)