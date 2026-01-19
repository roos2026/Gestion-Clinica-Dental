from datetime import date
from dominio.doctor import Doctor
from dominio.persona import Persona
from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor

class CrearDoctor:

    def __init__(self, repo_doctor: RepositorioDoctor):
          self.repo_doctor = repo_doctor

    def ejecutar(self, nombre: str, fecha_nacimiento: date, genero: str, email: str, telefono: str, direccion: str, documento_tipo: str, documento_numero: str, especialidad: str, licencia_medica: str, fecha_ingreso: date) -> Doctor:
        
        persona = Persona(
            id=None,
            nombre=nombre,
            fecha_nacimiento=fecha_nacimiento,
            genero=genero,
            email=email,
            telefono=telefono,
            direccion=direccion,
            documento_tipo=documento_tipo,
            documento_numero=documento_numero
        )

        nuevo_doctor = Doctor(
            id=None,
            persona=persona,
            especialidad=especialidad,
            licencia_medica=licencia_medica,
            fecha_ingreso=fecha_ingreso
        )
    
        self.repo_doctor.guardar(nuevo_doctor)
    
        return nuevo_doctor


 