from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento

class ObtenerTratamiento:

    def __init__(self, repositorio: RepositorioTratamiento):
        self.repositorio = repositorio

    def ejecutar(self, id_tratamiento):
        tratamiento = self.repositorio.obtener_por_id(id_tratamiento)

        if tratamiento is None:
            raise ValueError("Tratamiento no encontrado")
        
        return tratamiento
        