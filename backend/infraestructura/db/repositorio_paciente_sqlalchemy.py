# backend/infraestructura/db/repositorio_paciente_sqlalchemy.py
from typing import List, Optional
from sqlalchemy.orm import Session, joinedload

from casos_de_uso.paciente.repositorio_paciente import RepositorioPaciente
from dominio.paciente import Paciente
from dominio.persona import Persona
from infraestructura.db.base import SessionLocal
from infraestructura.db.modelos import PacienteORM, PersonaORM, DoctorORM, CitaORM


class RepositorioPacienteSQLAlchemy(RepositorioPaciente):
    """
    Implementación de SQLAlchemy para el repositorio de Pacientes.
    Maneja la persistencia de la entidad Paciente y su relación con Persona.
    """

    @staticmethod
    def _a_dominio(paciente_orm: PacienteORM) -> Paciente:
        """Convierte un objeto ORM a una entidad de dominio."""
        # Convertimos la persona asociada
        persona_orm = paciente_orm.persona
        persona = Persona(
            id=persona_orm.id,
            nombre=persona_orm.nombre,
            fecha_nacimiento=persona_orm.fecha_nacimiento,
            genero=persona_orm.genero,
            email=persona_orm.email,
            telefono=persona_orm.telefono,
            direccion=persona_orm.direccion,
            documento_tipo=persona_orm.documento_tipo,
            documento_numero=persona_orm.documento_numero
        )

        return Paciente(
            id=paciente_orm.id,
            persona=persona,
            numero_historial_clinico=paciente_orm.numero_historial_clinico,
            fecha_registro=paciente_orm.fecha_registro,
            observaciones=paciente_orm.observaciones
        )

    def generar_numero_historial(self) -> str:
        """Genera un número de historial clínico único (ej. HC-000001)."""
        session: Session = SessionLocal()
        try:
            count = session.query(PacienteORM).count()
            while True:
                count += 1
                numero = f"HC-{count:06d}"
                if not session.query(PacienteORM).filter_by(numero_historial_clinico=numero).first():
                    return numero
        finally:
            session.close()

    def guardar(self, paciente: Paciente) -> None:
        session: Session = SessionLocal()
        try:
            if paciente.id is not None:
                # Actualizar existente
                paciente_orm = session.query(PacienteORM).filter_by(id=paciente.id).first()
                if not paciente_orm:
                    raise ValueError(f"Paciente con id={paciente.id} no encontrado")

                # Al actualizar un paciente, solo se modifican sus datos específicos.
                # La persona asociada no se modifica desde aquí.

                # Actualizar datos de Paciente
                paciente_orm.numero_historial_clinico = paciente.numero_historial_clinico
                paciente_orm.fecha_registro = paciente.fecha_registro
                paciente_orm.observaciones = paciente.observaciones
            else:
                # Crear nuevo: Usamos el persona_id existente
                # Validar que existe la persona
                persona_existente = session.query(PersonaORM).filter_by(id=paciente.persona_id).first()
                if not persona_existente:
                    raise ValueError(f"Persona con id={paciente.persona_id} no encontrada")

                # Generar historial si no viene dado
                if not paciente.numero_historial_clinico:
                    paciente.numero_historial_clinico = self.generar_numero_historial()
                
                paciente_orm = PacienteORM(
                    persona_id=paciente.persona_id,
                    numero_historial_clinico=paciente.numero_historial_clinico,
                    fecha_registro=paciente.fecha_registro,
                    observaciones=paciente.observaciones
                )
                session.add(paciente_orm)
                session.flush()  # Obtener ID de paciente

                paciente.id = paciente_orm.id

                # Actualizar el objeto persona con los datos completos de la base de datos
                # para que la respuesta de la API contenga la información completa de la persona.
                paciente.persona = Persona(
                    id=persona_existente.id,
                    nombre=persona_existente.nombre,
                    fecha_nacimiento=persona_existente.fecha_nacimiento,
                    genero=persona_existente.genero,
                    email=persona_existente.email,
                    telefono=persona_existente.telefono,
                    direccion=persona_existente.direccion,
                    documento_tipo=persona_existente.documento_tipo,
                    documento_numero=persona_existente.documento_numero
                )

            session.commit()
        finally:
            session.close()

    def obtener_por_id(self, id: int) -> Optional[Paciente]:
        session: Session = SessionLocal()
        try:
            paciente_orm = (
                session.query(PacienteORM)
                .options(joinedload(PacienteORM.persona))
                .filter_by(id=id)
                .first()
            )
            if not paciente_orm:
                return None
            return self._a_dominio(paciente_orm)
        finally:
            session.close()

    def listar(self) -> List[Paciente]:
        session: Session = SessionLocal()
        try:
            pacientes_orm = (
                session.query(PacienteORM)
                .options(joinedload(PacienteORM.persona))
                .all()
            )
            return [self._a_dominio(p) for p in pacientes_orm]
        finally:
            session.close()

    def eliminar(self, id: int) -> None:
        session: Session = SessionLocal()
        try:
            paciente_orm = session.query(PacienteORM).filter_by(id=id).first()
            if paciente_orm:
                # Eliminar citas asociadas antes de eliminar el paciente
                # para evitar error de integridad (paciente_id NOT NULL)
                session.query(CitaORM).filter_by(paciente_id=id).delete()
                session.delete(paciente_orm)
                session.commit()
        finally:
            session.close()