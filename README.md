# 🏥 Gestión Clínica - Sistema de Gestión Médica

Sistema completo de gestión clínica desarrollado con arquitectura moderna, diseñado para administrar pacientes, doctores, citas y tratamientos en un entorno médico.

---

## 📋 Descripción General

**Gestión Clínica** es una aplicación web full-stack que permite la administración integral de una clínica médica. El sistema maneja:

- **Gestión de Personas**: Registro de información personal
- **Gestión de Pacientes**: Historia clínica y registro de pacientes
- **Gestión de Doctores**: Registro de médicos y sus especialidades
- **Gestión de Citas**: Programación y seguimiento de citas médicas
- **Gestión de Tratamientos**: Catálogo de tratamientos disponibles
- **Relación Citas-Tratamientos**: Asociación de tratamientos aplicados en cada cita
- **Sistema de Usuarios y Autenticación**: Control de acceso basado en roles (JWT)

---

## 🏗️ Arquitectura

### Backend (API REST)

**Tecnologías principales:**
- **FastAPI**: Framework web de alto rendimiento
- **SQLAlchemy**: ORM para manejo de base de datos
- **Python 3.13+**: Lenguaje de programación
- **JWT (python-jose)**: Tokens de autenticación
- **bcrypt/passlib**: Hash de contraseñas
- **PostgreSQL/MySQL/SQLite**: Base de datos (configurable)

**Estructura de Capas (Clean Architecture):**

```
backend/
├── api/
│   ├── routers/          # Endpoints REST
│   │   ├── usuarios.py   # Autenticación y gestión de usuarios
│   │   ├── pacientes.py  # CRUD de pacientes
│   │   ├── doctor.py     # CRUD de doctores
│   │   ├── citas.py      # CRUD de citas
│   │   ├── tratamientos.py # CRUD de tratamientos
│   │   ├── cita_tratamiento.py # Relación muchos a muchos
│   │   └── personas.py   # CRUD de personas
├── casos_de_uso/         # Casos de uso (lógica de negocio)
│   ├── usuario/
│   ├── paciente/
│   ├── doctor/
│   ├── cita/
│   ├── tratamiento/
│   ├── cita_tratamiento/
│   └── persona/
├── infraestructura/
│   ├── db/
│   │   ├── base.py           # Configuración SQLAlchemy
│   │   ├── modelos.py        # Modelos ORM
│   │   └── repositorio_*.py  # Repositorios SQLAlchemy
└── main.py               # Punto de entrada de la aplicación
```

**Patrones utilizados:**
- ✅ Clean Architecture / Hexagonal Architecture
- ✅ Repository Pattern
- ✅ Use Case Pattern
- ✅ Dependency Injection
- ✅ DTOs con Pydantic

---

### Frontend (SPA)

**Tecnologías principales:**
- **React 18**: Biblioteca de interfaz
- **Vite**: Build tool y development server
- **React Router DOM v6**: Enrutamiento del cliente
- **Axios**: Cliente HTTP para llamadas a la API
- **React Context API**: Gestión de estado global (autenticación)

**Estructura de carpetas:**

```
frontend/
├── src/
│   ├── components/
│   │   ├── Nav.jsx           # Barra de navegación
│   │   └── RutaPrivada.jsx   # Componente de protección de rutas
│   ├── context/
│   │   └── AuthContext.jsx   # Contexto de autenticación
│   ├── pages/
│   │   ├── Login.jsx               # Página de login
│   │   ├── Dashboard.jsx           # Panel principal
│   │   ├── RegistroPersona.jsx     # Formulario de persona
│   │   ├── RegistroPaciente.jsx    # Formulario de paciente
│   │   ├── RegistroDoctor.jsx      # Formulario de doctor
│   │   ├── RegistroTratamiento.jsx # Formulario de tratamiento
│   │   ├── RegistroCita.jsx        # Formulario de cita
│   │   ├── DetalleCita.jsx         # Detalles de cita
│   │   ├── RegistroUsuario.jsx     # Gestión de usuarios (admin)
│   │   └── PublicPeges.jsx         # Páginas públicas
│   ├── services/
│   │   └── api.js           # Configuración de Axios
│   ├── App.jsx              # Componente raíz y rutas
│   ├── main.jsx             # Punto de entrada
│   └── index.css            # Estilos globales
├── package.json
├── vite.config.js
└── README.md
```

---

## 🗄️ Modelo de Base de Datos

### Entidades principales:

```sql
-- Personas (información base)
personas
├── id (PK)
├── nombre
├── fecha_nacimiento
├── genero
├── email
├── telefono
├── direccion
├── documento_tipo
└── documento_numero

-- Pacientes (extiende persona)
pacientes
├── id (PK)
├── persona_id (FK → personas.id)
├── numero_historial_clinico
├── fecha_registro
└── observaciones

-- Doctores (extiende persona)
doctores
├── id (PK)
├── persona_id (FK → personas.id)
├── especialidad
├── licencia_medica
└── fecha_ingreso

-- Usuarios (para autenticación)
usuarios
├── id (PK)
├── username (unique)
├── password (hash)
└── rol (enum: 'doctor', 'admin')

-- Citas
citas
├── id (PK)
├── fecha_hora
├── paciente_id (FK → pacientes.id)
├── doctor_id (FK → doctores.id)
├── motivo_consulta
└── diagnostico

-- Tratamientos
tratamientos
├── id (PK)
├── nombre
├── duracion
└── costo

-- Relación Cita-Tratamiento (muchos a muchos)
cita_tratamientos
├── id (PK)
├── cita_id (FK → citas.id)
└── tratamiento_id (FK → tratamientos.id)
```

---

## 🔐 Sistema de Autenticación

### Flujo de autenticación:
1. Usuario envía credentials (`username`, `password`)
2. Backend valida credenciales con `AutenticarUsuario`
3. Si son válidas, genera JWT token con payload: `{"sub": usuario.id, "rol": usuario.rol}`
4. Frontend almacena token en `localStorage` y contexto global
5. Token se envía en headers de cada petición protegida
6. Backend valida token con dependencia `get_current_user`

### Roles disponibles:
- **admin**: Acceso completo a todas las funcionalidades
- **doctor**: Acceso a pacientes, citas y tratamientos

### Protección de rutas:
- Frontend: `RutaPrivada` component verifica si hay usuario autenticado
- Backend: Dependencies `get_current_user` protegen endpoints

---

## 🚀 Instalación y Ejecución

### Prerrequisitos:
- Python 3.10+
- Node.js 18+
- Docker & Docker Compose (opcional)

### Opción 1: Docker (Recomendada)

```bash
# Clonar el repositorio
cd gestion_clinica

# Construir y levantar servicios
docker-compose up --build

# Servicios disponibles:
# - Backend API: http://localhost:8000
# - Frontend App: http://localhost:3000
# - API Docs (Swagger): http://localhost:8000/docs
```

### Opción 2: Desarrollo Local

#### Backend:

```bash
cd backend

# Crear entorno virtual
python -m venv venv

# Activar (Windows)
venv\Scripts\activate
# Activar (Linux/Mac)
# source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno (opcional)
# Crear archivo .env con:
# DATABASE_URL=sqlite:///./clinica.db
# SECRET_KEY=tu_clave_secreta
# ALGORITHM=HS256
# ACCESS_TOKEN_EXPIRE_MINUTES=30

# Ejecutar la API
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# API disponible en: http://localhost:8000
# Documentación interactiva: http://localhost:8000/docs
```

#### Frontend:

```bash
cd frontend

# Instalar dependencias
npm install

# Configurar variable de entorno (opcional)
# Crear archivo .env con:
# VITE_API_URL=http://localhost:8000

# Ejecutar en desarrollo
npm run dev

# Aplicación disponible en: http://localhost:3000
```

---

## 📚 API Endpoints

### Autenticación
- `POST /usuarios/login` - Iniciar sesión → Token JWT

### Usuarios
- `GET /usuarios/` - Listar todos los usuarios
- `POST /usuarios/` - Crear nuevo usuario
- `GET /usuarios/{id}` - Obtener usuario por ID
- `PUT /usuarios/{id}` - Actualizar usuario
- `DELETE /usuarios/{id}` - Eliminar usuario

### Pacientes
- `GET /pacientes/` - Listar pacientes
- `POST /pacientes/` - Crear paciente
- `GET /pacientes/{id}` - Obtener paciente
- `PUT /pacientes/{id}` - Actualizar paciente
- `DELETE /pacientes/{id}` - Eliminar paciente

### Doctores
- `GET /doctores/` - Listar doctores
- `POST /doctores/` - Crear doctor
- `GET /doctores/{id}` - Obtener doctor
- `PUT /doctores/{id}` - Actualizar doctor
- `DELETE /doctores/{id}` - Eliminar doctor

### Citas
- `GET /citas/` - Listar citas
- `POST /citas/` - Programar cita
- `GET /citas/{id}` - Obtener cita
- `PUT /citas/{id}` - Actualizar cita
- `DELETE /citas/{id}` - Cancelar cita

### Tratamientos
- `GET /tratamientos/` - Listar tratamientos
- `POST /tratamientos/` - Crear tratamiento
- `GET /tratamientos/{id}` - Obtener tratamiento
- `PUT /tratamientos/{id}` - Actualizar tratamiento
- `DELETE /tratamientos/{id}` - Eliminar tratamiento

### Cita-Tratamiento
- `GET /cita-tratamientos/` - Listar relaciones
- `POST /cita-tratamientos/` - Asociar tratamiento a cita
- `DELETE /cita-tratamientos/{id}` - Desasociar tratamiento

### Personas
- `GET /personas/` - Listar personas
- `POST /personas/` - Crear persona
- `GET /personas/{id}` - Obtener persona
- `PUT /personas/{id}` - Actualizar persona
- `DELETE /personas/{id}` - Eliminar persona

---

## 🎯 Características Clave

### Backend:
- ✅ API RESTful con FastAPI
- ✅ Autenticación JWT con roles
- ✅ Validación de datos con Pydantic
- ✅ Arquitectura limpia y escalable
- ✅ Repository pattern para abstracción de datos
- ✅ Use cases para lógica de negocio
- ✅ Documentación automática OpenAPI/Swagger
- ✅ Manejo de errores personalizados
- ✅ SQLAlchemy ORM
- ✅ Base de datos SQLite (fácil migración a PostgreSQL)

### Frontend:
- ✅ React 18 con Hooks
- ✅ React Router para SPA
- ✅ Context API para estado global
- ✅ Diseño responsive con CSS Grid/Flexbox
- ✅ Formularios controlados
- ✅ Protección de rutas privadas
- ✅ Control de sesión persistente (localStorage)
- ✅ Estilos integrados (CSS-in-JS)
- ✅ Manejo de estados de carga
- ✅ Interfaces adaptables a móviles

### DevOps:
- ✅ Docker Compose para orquestación
- ✅ Separación de servicios backend/frontend
- ✅ Hot reload en desarrollo
- ✅ Puertos configurados:
  - Frontend: 3000
  - Backend: 8000
  - API Docs: 8000/docs

---

## 🔄 Flujos Principales

### 1. Registro de Paciente:
1. Usuario autenticado accede a "Registro Persona"
2. Se crea registro en tabla `personas`
3. Se crea registro en tabla `pacientes` vinculado a la persona
4. Asignación de número de historial clínico

### 2. Programación de Cita:
1. Usuario accede a "Registro Cita"
2. Selecciona paciente (de lista de pacientes)
3. Selecciona doctor (de lista de doctores)
4. Ingresa fecha/hora y motivo de consulta
5. Se crea cita con diagnóstico inicial vacío
6. Opcional: Asociar tratamientos en la misma vista

### 3. Autenticación:
1. Usuario ingresa credenciales en Login
2. Frontend envía POST a `/usuarios/login`
3. Backend valida y genera JWT (15 min validez por defecto)
4. Token guardado en localStorage y Authorization header
5. Frontend navega a dashboard con datos del usuario

---

## 🧪 Testing

Para ejecutar pruebas (configurar cuando se agreguen):

```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

---

## 📁 Estructura del Proyecto

```
gestion_clinica/
├── backend/
│   ├── api/
│   ├── casos_de_uso/
│   ├── infraestructura/
│   ├── main.py
│   ├── init_db.py
│   ├── requirements.txt
│   └── clinica.db (generado automáticamente)
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.js
│   └── README.md
├── docker-compose.yml
└── README.md (este archivo)
```

---

## 🔧 Configuración

### Variables de Entorno Backend (.env):

```env
# Base de datos
DATABASE_URL=sqlite:///./clinica.db
# O para PostgreSQL:
# DATABASE_URL=postgresql://user:password@localhost/dbname

# JWT
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Variables de Entorno Frontend (.env):

```env
# URL de la API backend
VITE_API_URL=http://localhost:8000
```

---

## 📈 Mejoras Futuras

- [ ] Tests unitarios y de integración
- [ ] Reportes y estadísticas en dashboard
- [ ] Exportación de datos (PDF, Excel)
- [ ] Notificaciones por email
- [ ] Historia clínica completa con evolución
- [ ] Receta médica digital
- [ ] Agenda de disponibilidad de doctores
- [ ] Sistema de recordatorios por SMS/email
- [ ] Multi-idioma (i18n)
- [ ] Tema oscuro/claro
- [ ] Logs estructurados con sentry
- [ ] CI/CD pipeline

---

## 📄 Licencia

Este proyecto está en desarrollo activo.

---

## 👥 Autor

**Rusber Chalas**

Proyecto de gestión clínica - 2025

---

## 📞 Soporte

Para reportar bugs o solicitar features, crear un issue en el repositorio del proyecto.
