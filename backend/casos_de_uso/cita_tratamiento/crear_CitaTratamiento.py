# backend/casos_de_uso/cita_tratamiento/crear_CitaTratamiento.py
from dominio.cita_tratamiento import CitaTratamiento
from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento
from dominio.excepciones import CitaNoEncontradaError, TratamientoNoEncontradoError

class CrearCitaTratamiento:
    def __init__(
        self,
        repo_cita_tratamiento: RepositorioCitaTratamiento,
        repo_cita: RepositorioCita,
        repo_tratamiento: RepositorioTratamiento
    ):
        self.repo_cita_tratamiento = repo_cita_tratamiento
        self.repo_cita = repo_cita
        self.repo_tratamiento = repo_tratamiento

    def ejecutar(self, cita_id: int, tratamiento_id: int) -> CitaTratamiento:
        cita = self.repo_cita.obtener_por_id(cita_id)
        if not cita:
            raise CitaNoEncontradaError(f"La cita con ID {cita_id} no fue encontrada.")
        tratamiento = self.repo_tratamiento.obtener_por_id(tratamiento_id)
        if not tratamiento:
            raise TratamientoNoEncontradoError(f"El tratamiento con ID {tratamiento_id} no fue encontrado.")
        
        cita_tratamiento = CitaTratamiento(id=None, cita=cita, tratamiento=tratamiento)
        self.repo_cita_tratamiento.guardar(cita_tratamiento)
        return cita_tratamiento