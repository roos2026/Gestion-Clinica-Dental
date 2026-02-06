import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    host: '0.0.0.0',   // 🔥 Esto es lo que permite acceder desde fuera
    port: 3000         // Asegúrate de usar el mismo puerto que en docker-compose
  }
})
