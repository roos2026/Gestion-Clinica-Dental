from sqlalchemy import Column, Integer, DateTime, ForeignKey,  String, Date, Table, Float
from sqlalchemy.orm import relationship

from infraestructura.db.base import Base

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

class cita_tratamientoORM(Base):
    __tablename__ = "cita_tratamiento"

    id = Column(Integer, primary_key=True)
    cita_id = Column(Integer, ForeignKey("citas.id"))
    tratamiento_id = Column(Integer, ForeignKey("tratamientos.id"))
    reseña = Column(String, nullable=True)

    cita = relationship("CitaORM", backref="cita_tratamientos_link")
    tratamiento = relationship("TratamientoORM", backref="cita_tratamientos_link")


class CitaORM(Base):
    __tablename__ = "citas"

    id = Column(Integer, primary_key=True)
    fecha_inicio = Column(DateTime, nullable=False)
    paciente_id = Column(Integer, ForeignKey("pacientes.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("empleados.id"), nullable=False)

    paciente = relationship("PacienteORM")
    doctor = relationship("EmpleadoORM")