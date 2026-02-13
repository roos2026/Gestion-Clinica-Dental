import React from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

export default function Nav(){
  const { usuario, logout } = useAuth()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <header className="site-nav">
      <div style={{display:'flex',alignItems:'center',gap:12}}>
        <div style={{width:36,height:36,background:'#fff',borderRadius:8,display:'flex',alignItems:'center',justifyContent:'center',color:'#0b5fff',fontWeight:700}}>GC</div>
        <div className="title">Gestión Clínica</div>
      </div>
      <nav>
        <Link to="/registro-persona">Registro Persona</Link>
        <Link to="/pacientes">Pacientes</Link>
        <Link to="/doctores">Doctores</Link>
        <Link to="/tratamientos">Tratamientos</Link>
        <Link to="/citas">Citas</Link>
        {usuario?.rol === 'admin' && <Link to="/usuarios">Usuarios</Link>}
    
        
        <button onClick={handleLogout} style={{marginLeft: '1rem', background: 'none', border: '1px solid currentColor', borderRadius: '4px', padding: '0.25rem 0.5rem', cursor: 'pointer', color: 'inherit'}}>
          Salir
        </button>
      </nav>
    </header>
  )
}
