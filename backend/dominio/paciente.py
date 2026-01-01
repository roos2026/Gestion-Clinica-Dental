from datetime import date


class Paciente:
    def __init__(self, id: int, nombre: str, fecha_nacimiento: date, telefono: str):
        self.id = id
        self.nombre = nombre
        self.fecha_nacimiento = fecha_nacimiento
        self.telefono = telefono

        self._validar()

    def _validar(self):
        if not self.nombre:
            raise ValueError("El nombre del paciente es obligatorio")

        if self.fecha_nacimiento > date.today():
            raise ValueError("La fecha de nacimiento no puede ser futura")

        if not self.telefono:
            raise ValueError("El teléfono es obligatorio")

    def edad(self) -> int:
        hoy = date.today()
        return hoy.year - self.fecha_nacimiento.year
