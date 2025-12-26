class Tratamiento:
    def __init__(self, nombre: str, duracion: int, costo: float):
        self.nombre = nombre
        self.duracion = duracion
        self.costo = costo

        self._validar()

    def _validar(self):
        if not self.nombre:
            raise ValueError("El nombre del tratamiento es obligatorio")
            
        if self.costo < 0:
            raise ValueError("El costo no puede ser negativo")

        if self.duracion <= 0:
            raise ValueError("La duracion debe ser mayor a cero")