"""
Contenedor de Inyección de Dependencias.
Centraliza la creación de instancias de repositorios para inyectarlos en FastAPI.
"""

from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento
from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from casos_de_uso.persona.repositorio_persona import RepositorioPersona
from casos_de_uso.cita.repositorio_cita import RepositorioCita
from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor
from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento
from casos_de_uso.usuario.repositorio_usuario import RepositorioUsuario

from infraestructura.db.repositorio_paciente_sqlalchemy import RepositorioPacienteSQLAlchemy
from infraestructura.db.repositorio_persona_sqlalchemy import RepositorioPersonaSQLAlchemy
from infraestructura.db.repositorio_cita_sqlalchemy import RepositorioCitaSQLAlchemy
from infraestructura.db.repositorio_doctor_sqlalchemy import RepositorioDoctorSQLAlchemy
from infraestructura.db.repositorio_tratamiento_sqlalchemy import RepositorioTratamientoSQLAlchemy
from infraestructura.db.repositorio_cita_tratamiento_sqlalchemy import RepositorioCitaTratamientoSQLAlchemy
from infraestructura.db.repositorio_usuario_sqlalchemy import RepositorioUsuarioSQLAlchemy

def obtener_repositorio_paciente() -> RepositorioPaciente:
    """Inyecta el repositorio de pacientes."""
    return RepositorioPacienteSQLAlchemy()

def obtener_repositorio_persona() -> RepositorioPersona:
    """Inyecta el repositorio de personas."""
    return RepositorioPersonaSQLAlchemy()


def obtener_repositorio_cita() -> RepositorioCita:
    """Inyecta el repositorio de citas."""
    return RepositorioCitaSQLAlchemy()


def obtener_repositorio_doctor() -> RepositorioDoctor:
    """Inyecta el repositorio de doctores."""
    return RepositorioDoctorSQLAlchemy()


def obtener_repositorio_tratamiento() -> RepositorioTratamiento:
    """Inyecta el repositorio de tratamientos."""
    return RepositorioTratamientoSQLAlchemy()

def obtener_repositorio_cita_tratamiento() -> RepositorioCitaTratamiento:
    """Inyecta el repositorio de citas-tratamientos."""
    return RepositorioCitaTratamientoSQLAlchemy()

def obtener_repositorio_usuario() -> RepositorioUsuario:
    """Inyecta el repositorio de usuarios."""
    return RepositorioUsuarioSQLAlchemy()