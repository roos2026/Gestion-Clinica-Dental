class PacienteNoEncontradoError(Exception):
    """Se lanza cuando el paciente no existe en el repositorio."""
    pass

class PersonaNoEncontradaError(Exception):
    """Se lanza cuando la persona no existe en el repositorio."""
    pass

class EmpleadoNoEncontradoError(Exception):
    """Se lanza cuando el empleado no existe en el repositorio."""
    pass

class DoctorNoEncontradoError(Exception):
    """Se lanza cuando el doctor no existe en el repositorio."""
    pass

class CitaEnPasadoError(Exception):
    """Se lanza cuando se intenta crear una cita en el pasado."""
    pass

class CitaSolapadaError(Exception):
    """Se lanza cuando el doctor ya tiene una cita en ese horario."""
    pass

class CitaNoEncontradaError(Exception):
    """Se lanza cuando se intenta cancelar o acceder a una cita inexistente."""
    pass

class TratamientoNoEncontradoError(Exception):
    """Se lanza cuando el tratamiento no existe en el repositorio."""
    pass

class CitaTratamientoNoEncontradoError(Exception):
    """Se lanza cuando la asignación de tratamiento no existe."""
    pass

class CredencialesInvalidasError(Exception):
    """Se lanza cuando el usuario o la contraseña no coinciden."""
    pass

class UsuarioNoEncontradoError(Exception):
    """Se lanza cuando el usuario no existe en el repositorio."""
    pass

class UsuarioYaExisteError(Exception):
    """Se lanza cuando se intenta crear un usuario con un username existente."""
    pass

class FechaInvalidaError(ValueError):
    """Se lanza cuando una fecha no cumple con las reglas de negocio (ej. fecha futura)."""
    pass

class ValorInvalidoError(ValueError):
    """Se lanza cuando un valor no cumple con las reglas de negocio."""
    pass