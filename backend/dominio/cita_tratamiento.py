from dominio.cita import Cita 
from dominio.tratamiento import Tratamiento

class CitaTratamiento:
    def __init__(self, id: int, cita: Cita, tratamiento: Tratamiento, reseña: str ):
        self.id = id 
        self.cita = cita
        self.tratamiento = tratamiento
        self.reseña = reseña


    def validar(self):
        if self.cita.estado != "activa":
            raise ValueError("La cita debe estar activada para asignar un tratamiento")
        
    def campos_obligatorios(self):
        if not self.cita or not self.tratamiento:
            raise ValueError("La cita y el tratamiento son obligatorios")