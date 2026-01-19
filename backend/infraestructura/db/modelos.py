from sqlalchemy import Column, Integer, String, Date, ForeignKey, Float, DateTime
from sqlalchemy.orm import relationship
from infraestructura.db.base import Base

class PersonaORM(Base):
    __tablename__ = "personas"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String, nullable=False)
    fecha_nacimiento = Column(Date, nullable=False)
    genero = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    telefono = Column(String, nullable=False)
    direccion = Column(String, nullable=False)
    documento_tipo = Column(String, nullable=False)
    documento_numero = Column(String, nullable=False, unique=True)
    
    # Relaciones para acceder desde persona a sus roles específicos
    paciente = relationship("PacienteORM", back_populates="persona", uselist=False)
    doctor = relationship("DoctorORM", back_populates="persona", uselist=False)

class PacienteORM(Base):
    __tablename__ = "pacientes"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    persona_id = Column(Integer, ForeignKey("personas.id"), unique=True, nullable=False)
    numero_historial_clinico = Column(String, unique=True, nullable=False)
    fecha_registro = Column(Date, nullable=False)
    observaciones = Column(String, nullable=True)

    persona = relationship("PersonaORM", back_populates="paciente")
    citas = relationship("CitaORM", back_populates="paciente")

class DoctorORM(Base):
    __tablename__ = "doctores"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    persona_id = Column(Integer, ForeignKey("personas.id"), unique=True, nullable=False)
    especialidad = Column(String, nullable=False)
    licencia_medica = Column(String, unique=True, nullable=False)
    fecha_ingreso = Column(Date, nullable=False)

    persona = relationship("PersonaORM", back_populates="doctor")
    citas = relationship("CitaORM", back_populates="doctor")

from sqlalchemy import Enum as SQLAlchemyEnum
import enum

class RolUsuario(enum.Enum):
    DOCTOR = "doctor"
    ADMIN = "admin"

class UsuarioORM(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    rol = Column(SQLAlchemyEnum(RolUsuario), nullable=False)

class TratamientoORM(Base):
    __tablename__ = "tratamientos"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre = Column(String, nullable=False)
    duracion = Column(Integer, nullable=False) # Duración en minutos o la unidad que decidas
    costo = Column(String, nullable=False)

    citas_asociadas = relationship("cita_tratamientoORM", back_populates="tratamiento")

class CitaORM(Base):
    __tablename__ = "citas"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    fecha_hora = Column(DateTime, nullable=False)
    paciente_id = Column(Integer, ForeignKey("pacientes.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctores.id"), nullable=False)
    motivo_consulta = Column(String, nullable=False)
    diagnostico = Column(String, nullable=True)

    paciente = relationship("PacienteORM", back_populates="citas")
    doctor = relationship("DoctorORM", back_populates="citas")
    tratamientos = relationship("cita_tratamientoORM", back_populates="cita")

class cita_tratamientoORM(Base):
    __tablename__ = "cita_tratamientos"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    cita_id = Column(Integer, ForeignKey("citas.id"), nullable=False)
    tratamiento_id = Column(Integer, ForeignKey("tratamientos.id"), nullable=False)
    
    cita = relationship("CitaORM", back_populates="tratamientos")
    tratamiento = relationship("TratamientoORM", back_populates="citas_asociadas")
