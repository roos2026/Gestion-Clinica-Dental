from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from infraestructura.db.repositorio_paciente_sqlalchemy import RepositorioPacienteSQLAlchemy

from casos_de_uso.usuario.repositorio_usuario import RepositorioUsuario
from infraestructura.db.repositorio_usuario_sqlalchemy import RepositorioUsuarioSQLAlchemy

from casos_de_uso.doctor.repositorio_doctor import RepositorioDoctor
from infraestructura.db.repositorio_doctor_sqlalchemy import RepositorioDoctorSQLAlchemy

from casos_de_uso.cita.repositorio_cita import RepositorioCita
from infraestructura.db.repositorio_cita_sqlalchemy import RepositorioCitaSQLAlchemy

from casos_de_uso.tratamiento.repositorio_tratamiento import RepositorioTratamiento
from infraestructura.db.repositorio_tratamiento_sqlalchemy import RepositorioTratamientoSQLAlchemy

from casos_de_uso.cita_tratamiento.repositorio_CitaTratamiento import RepositorioCitaTratamiento
from infraestructura.db.repositorio_cita_tratamiento_sqlalchemy import RepositorioCitaTratamientoSQLAlchemy

def obtener_repositorio_paciente() -> RepositorioPaciente:
    return RepositorioPacienteSQLAlchemy()

def obtener_repositorio_usuario() -> RepositorioUsuario:
    return RepositorioUsuarioSQLAlchemy()

def obtener_repositorio_doctor() -> RepositorioDoctor:
    return RepositorioDoctorSQLAlchemy()

def obtener_repositorio_cita() -> RepositorioCita:
    return RepositorioCitaSQLAlchemy()

def obtener_repositorio_tratamiento() -> RepositorioTratamiento:
    return RepositorioTratamientoSQLAlchemy()

def obtener_repositorio_cita_tratamiento() -> RepositorioCitaTratamiento:
    return RepositorioCitaTratamientoSQLAlchemy()