import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    host: '0.0.0.0',
    // Match the backend's published host port from docker-compose.yml.
    // Port 8080 is reserved by another local project (ShopSphere).
    proxy: { '/api': 'http://localhost:8085' },
  },
})
