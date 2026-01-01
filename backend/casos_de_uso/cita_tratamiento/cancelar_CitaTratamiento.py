from dominio.excepciones import CitaTratamientoNoEncontradoError
from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento

class CancelarCitaTratamiento:
    def __init__(self, repositorio: RepositorioCitaTratamiento):
        self.repositorio = repositorio

    def ejecutar(self, id: int):
        cita_tratamiento = self.repositorio.obtener_por_id(id)
        if cita_tratamiento is None:
            raise CitaTratamientoNoEncontradoError(f"El tratamiento asignado con id {id} no existe")

        if cita_tratamiento.cita.estado != "activa":
            raise ValueError("No se puede eliminar un tratamiento de una cita que no está activa")

        self.repositorio.eliminar(id)