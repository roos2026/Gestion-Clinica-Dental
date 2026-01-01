"""
Contenedor de Inyección de Dependencias.
Centraliza la creación de instancias de repositorios para inyectarlos en FastAPI.
"""

from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.empleado.repositorio_empleado import RepositorioEmpleado
from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento

from infraestructura.db.repositorio_paciente_sqlalchemy import RepositorioPacienteSQLAlchemy
from infraestructura.db.repositorio_cita_sqlalchemy import RepositorioCitaSQLAlchemy
from infraestructura.db.repositorio_empleado_sqlalchemy import RepositorioEmpleadoSQLAlchemy
from infraestructura.db.repositorio_tratamiento_sqlalchemy import RepositorioTratamientoSQLAlchemy
from infraestructura.db.repositorio_cita_tratamiento_sqlalchemy import RepositorioCitaTratamientoSQLAlchemy

def obtener_repositorio_paciente() -> RepositorioPaciente:
    """Inyecta el repositorio de pacientes."""
    return RepositorioPacienteSQLAlchemy()


def obtener_repositorio_cita() -> RepositorioCita:
    """Inyecta el repositorio de citas."""
    return RepositorioCitaSQLAlchemy()


def obtener_repositorio_empleado() -> RepositorioEmpleado:
    """Inyecta el repositorio de empleados."""
    return RepositorioEmpleadoSQLAlchemy()


def obtener_repositorio_tratamiento() -> RepositorioTratamiento:
    """Inyecta el repositorio de tratamientos."""
    return RepositorioTratamientoSQLAlchemy()

def obtener_repositorio_cita_tratamiento() -> RepositorioCitaTratamiento:
    """Inyecta el repositorio de citas-tratamientos."""
    return RepositorioCitaTratamientoSQLAlchemy()