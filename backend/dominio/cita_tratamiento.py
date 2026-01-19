from dominio.cita import Cita 
from dominio.tratamiento import Tratamiento
from dominio.excepciones import ValorInvalidoError

class CitaTratamiento:
    def __init__(self, id: int, cita: Cita, tratamiento: Tratamiento):
        self.id = id 
        self.cita = cita
        self.tratamiento = tratamiento
        

        self._validar()
        
    def _validar(self):
        if not self.cita or not self.tratamiento:
            raise ValorInvalidoError("La cita y el tratamiento son obligatorios")
        
  