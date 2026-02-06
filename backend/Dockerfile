FROM python:3.10-slim

WORKDIR /app

# Instalar dependencias del sistema necesarias para psycopg2
RUN apt-get update && apt-get install -y libpq-dev gcc && rm -rf /var/lib/apt/lists/*

# Copiar requirements e instalar dependencias de Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código del backend dentro de una carpeta 'backend' para mantener la estructura de paquetes
COPY . /app/backend

# Configurar PYTHONPATH para que Python encuentre tanto el paquete 'backend' como los módulos internos
ENV PYTHONPATH=/app:/app/backend

EXPOSE 8000

# Ejecutar la aplicación
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]