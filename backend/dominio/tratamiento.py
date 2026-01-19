from dominio.excepciones import ValorInvalidoError

class Tratamiento:
    def __init__(self, id: int, nombre: str, duracion: int, costo: float):
        self.id = id
        self.nombre = nombre
        self.duracion = duracion
        self.costo = costo

        self._validar()

    def _validar(self):
        if not self.nombre:
            raise ValorInvalidoError("El nombre del tratamiento es obligatorio")
            
        if self.costo < 0:
            raise ValorInvalidoError("El costo no puede ser negativo")

        if self.duracion <= 0:
            raise ValorInvalidoError("La duracion debe ser mayor a cero")