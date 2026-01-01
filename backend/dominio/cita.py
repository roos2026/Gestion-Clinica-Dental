from datetime import datetime, timedelta
from dominio.empleado import Empleado
from dominio.paciente import Paciente



class Cita:
    def __init__( self, id: int, fecha_inicio: datetime, paciente: Paciente, empleado: Empleado, estado: str = "activa"):
        self.id = id
        self.fecha_inicio = fecha_inicio
        self.paciente = paciente
        self.empleado = empleado
        self.estado = estado
        self._validar()
  

    def _validar(self):
        if self.fecha_inicio < datetime.now():
            raise ValueError("La cita no puede ser en el pasado")
        if self.empleado.rol.lower() != "doctor":
            raise ValueError("Solo un doctor puede atender una cita")
        
    def fecha_fin(self) -> datetime:
        return self.fecha_inicio + timedelta(hours=1)
    
    def cancelar(self):
        self.estado = "cancelada"
    
    def finalizar(self):
        self.estado = "finalizada"