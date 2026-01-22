from datetime import date
from dominio.doctor import Doctor
from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor

class PersonaReferencia:
    def __init__(self, id: int):
        self.id = id

class CrearDoctor:

    def __init__(self, repo_doctor: RepositorioDoctor):
          self.repo_doctor = repo_doctor

    def ejecutar(self, persona_id: int, especialidad: str, licencia_medica: str, fecha_ingreso: date) -> Doctor:

        nuevo_doctor = Doctor(
            id=None,
            persona=PersonaReferencia(id=persona_id),
            especialidad=especialidad,
            licencia_medica=licencia_medica,
            fecha_ingreso=fecha_ingreso
        )
    
        self.repo_doctor.guardar(nuevo_doctor)
    
        return nuevo_doctor


 