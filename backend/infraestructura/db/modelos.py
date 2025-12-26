from sqlalchemy import Column, Integer, DateTime, ForeignKey, Enum,  String, Date, Table, Float
from sqlalchemy.orm import relationship

from infraestructura.db.base import Base
from dominio.cita import EstadoCita



class PacienteORM(Base):
    __tablename__ = "pacientes"

    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    fecha_nacimiento = Column(Date, nullable=False)
    telefono = Column(String, nullable=False)

class EmpleadoORM(Base):
    __tablename__ = "empleados"

    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    rol = Column(String, nullable=False)
    salario = Column(Float, nullable=False)
    telefono = Column(String, nullable=False)

class TratamientoORM(Base):
    __tablename__ = "tratamientos"

    id = Column(Integer, primary_key=True)
    nombre = Column(String, nullable=False)
    costo = Column(Float, nullable=False)
    duracion = Column(Integer, nullable=False)

cita_tratamiento = Table(
    "cita_tratamiento",
    Base.metadata,
    Column("cita_id", Integer, ForeignKey("citas.id")),
    Column("tratamiento_id", Integer, ForeignKey("tratamientos.id")),
)

class CitaORM(Base):
    __tablename__ = "citas"

    id = Column(Integer, primary_key=True)
    fecha_inicio = Column(DateTime, nullable=False)
    estado = Column(Enum(EstadoCita), nullable=False)

    paciente_id = Column(Integer, ForeignKey("pacientes.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("empleados.id"), nullable=False)

    paciente = relationship("PacienteORM")
    doctor = relationship("EmpleadoORM")
    tratamientos = relationship(
        "TratamientoORM",
        secondary=cita_tratamiento
    )
