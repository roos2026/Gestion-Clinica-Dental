from dominio.cita import Cita
from dominio.tratamiento import Tratamiento
from dominio.cita_tratamiento import CitaTratamiento
from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento

class CrearCitaTratamiento:
    def __init__(self, repositorio: RepositorioCitaTratamiento):
        self.repositorio = repositorio

    def ejecutar(self, cita: Cita, tratamiento: Tratamiento, reseña: str) -> CitaTratamiento:
        cita_tratamiento = CitaTratamiento(id=None, cita=cita, tratamiento=tratamiento, reseña=reseña)
        cita_tratamiento.campos_obligatorios()
        cita_tratamiento.validar()
        self.repositorio.guardar(cita_tratamiento)
        return cita_tratamiento