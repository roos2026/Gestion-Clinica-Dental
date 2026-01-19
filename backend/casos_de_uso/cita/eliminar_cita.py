from casos_de_uso.cita.repositorio_cita import RepositorioCita
from dominio.excepciones import CitaNoEncontradaError

class EliminarCita:
    """
    Caso de uso para eliminar una cita del sistema.
    """

    def __init__(self, repo_cita: RepositorioCita):
        self.repo_cita = repo_cita

    def ejecutar(self, id: int) -> None:
        cita = self.repo_cita.obtener_por_id(id)
        if not cita:
            raise CitaNoEncontradaError(f"Cita con id {id} no existe")
        
        self.repo_cita.eliminar(id)