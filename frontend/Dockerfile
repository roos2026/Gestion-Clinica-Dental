FROM node:18-alpine

WORKDIR /app

# Copiar archivos de dependencias
COPY package*.json ./

# Instalar dependencias
RUN npm install

# Copiar el resto del código fuente
COPY . .

EXPOSE 3000

# Comando de inicio (ajusta 'start' según tu package.json, ej: 'dev' o 'serve')
CMD ["npm", "run", "dev"]