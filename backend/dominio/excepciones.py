class PacienteNoEncontradoError(Exception):
    """Se lanza cuando el paciente no existe en el repositorio."""
    pass

class EmpleadoNoEncontradoError(Exception):
    """Se lanza cuando el empleado no existe en el repositorio."""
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

class CitaTratamientoNoEncontradoError(Exception):
    """Se lanza cuando la asignación de tratamiento no existe."""
    pass