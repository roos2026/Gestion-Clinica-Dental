import React from 'react'
import { Routes, Route, Navigate, Outlet } from 'react-router-dom'
import { AuthProvider } from './context/AuthContext'

import RutaPrivada from './components/RutaPrivada'
import Nav from './components/Nav'
import Login from './pages/Login'
import Dashboard from './pages/Dashboard'
import RegistroPersona from './pages/RegistroPersona'
import RegistroPaciente from './pages/RegistroPaciente'
import RegistroDoctor from './pages/RegistroDoctor'
import RegistroTratamiento from './pages/RegistroTratamiento'
import RegistroCita from './pages/RegistroCita'
import DetalleCita from './pages/DetalleCita'
import RegistroUsuario from './pages/RegistroUsuario'
import PublicPage from './pages/PublicPeges'

const Layout = () => {
  return (
    <>
      <Nav />
      <div style={{ padding: '2rem' }}>
        <Outlet />
      </div>
    </>
  )
}

export default function App() {
  return (
    <AuthProvider>
      <style>{`
        :root { --primary: #0b5fff; --bg: #f4f6f8; --text: #333; --border: #e0e0e0; }
        body { margin: 0; font-family: system-ui, -apple-system, sans-serif; background: var(--bg); color: var(--text); }
        .container { width: 100%; max-width: 1200px; margin: 0 auto; padding: 20px; box-sizing: border-box; }
        
        /* Navegación */
        .site-nav { background: #fff; border-bottom: 1px solid var(--border); padding: 10px 20px; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px; }
        .site-nav .title { font-weight: 700; font-size: 1.1rem; color: #333; }
        .site-nav nav { display: flex; gap: 15px; flex-wrap: wrap; }
        .site-nav nav a { text-decoration: none; color: #555; font-weight: 500; }
        .site-nav nav a:hover { color: var(--primary); }

        /* Tarjetas y Layout */
        .card { background: #fff; border: 1px solid var(--border); border-radius: 8px; padding: 20px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); margin-bottom: 20px; }
        .row { display: flex; gap: 15px; flex-wrap: wrap; align-items: flex-end; }
        .form-col { display: flex; flex-direction: column; gap: 6px; flex: 1; min-width: 200px; }
        .field-inline { flex: 1; }
        
        /* Inputs y Botones */
        input, select, textarea { padding: 10px; border: 1px solid #ccc; border-radius: 6px; font-size: 14px; width: 100%; box-sizing: border-box; }
        label { font-weight: 500; font-size: 0.9rem; color: #555; }
        button { padding: 10px 16px; border: none; border-radius: 6px; cursor: pointer; font-weight: 600; background: #e0e0e0; color: #333; transition: 0.2s; }
        button:hover { background: #d0d0d0; }
        button.primary { background: var(--primary); color: #fff; }
        button.primary:hover { background: #004ad9; }
        button.btn-danger { background: #ff4d4f; color: #fff; }
        button.btn-danger:hover { background: #d9363e; }

        /* Grillas y Listas */
        .grid { display: flex; flex-direction: column; gap: 10px; }
        .list-item { display: flex; flex-direction: row; align-items: center; justify-content: space-between; padding: 16px 20px; margin-bottom: 0; }
        .list-item > div:first-child { flex: 1; padding-right: 15px; }
        .list-item .meta { color: #666; font-size: 0.9rem; margin-top: 4px; }
        .list-item .actions { margin-top: 0; display: flex; gap: 10px; justify-content: flex-end; flex-shrink: 0; }

        /* Ajustes para Móviles */
        @media (max-width: 768px) {
          .site-nav { flex-direction: column; align-items: stretch; }
          .site-nav nav { overflow-x: auto; padding-bottom: 5px; }
          .site-nav nav a { background: #f0f0f0; padding: 6px 12px; border-radius: 20px; white-space: nowrap; }
          .list-item { flex-direction: column; align-items: stretch; }
          .list-item > div:first-child { padding-right: 0; margin-bottom: 10px; }
          .list-item .actions { margin-top: 0; justify-content: stretch; }
          .row { flex-direction: column; align-items: stretch; }
          .form-col { width: 100%; min-width: 0; }
          .actions button { flex: 1; } /* Botones grandes para tocar fácil */
        }
      `}</style>
      <Routes>
        {/* <Route path="/" element={<PublicPage/>}/> */}
        <Route path="/login" element={<Login />} />
        <Route path="/" element={<Navigate to="/dashboard" />} />
        
        <Route element={<RutaPrivada><Layout /></RutaPrivada>}>
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/registro-persona" element={<RegistroPersona />} />
          <Route path="/pacientes" element={<RegistroPaciente />} />
          <Route path="/doctores" element={<RegistroDoctor />} />
          <Route path="/tratamientos" element={<RegistroTratamiento />} />
          <Route path="/citas" element={<RegistroCita />} />
          <Route path="/citas/:id/detalle" element={<DetalleCita />} />
          <Route path="/usuarios" element={<RegistroUsuario />} />
        </Route>

        <Route path="*" element={<Navigate to="/dashboard" />} />
      </Routes>
    </AuthProvider>
  )
}
