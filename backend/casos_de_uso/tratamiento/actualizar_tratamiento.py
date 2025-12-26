from dominio.tratamiento import Tratamiento
from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento

class ActualizarTratamiento:
    def __init__(self, repositorio: RepositorioTratamiento):
        self.repositorio = repositorio

    def ejecutar(self, tratamiento_id: int, nombre, duracion, costo):
        tratamiento = self.repositorio.obtener_por_id(tratamiento_id)   

        if tratamiento in None:
            raise ValueError("Tratamiento no encontrado")
        
        tratamiento.nombre =nombre
        tratamiento.duracion = duracion
        tratamiento.costo = costo

        tratamiento._validar()

        self.repositorio.guardar(tratamiento)
        
        return tratamiento
