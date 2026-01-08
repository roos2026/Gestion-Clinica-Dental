import React from 'react'
import { Link } from 'react-router-dom'

export default function Nav(){
  return (
    <header className="site-nav">
      <div style={{display:'flex',alignItems:'center',gap:12}}>
        <div style={{width:36,height:36,background:'#fff',borderRadius:8,display:'flex',alignItems:'center',justifyContent:'center',color:'#0b5fff',fontWeight:700}}>GC</div>
        <div className="title">Gestión Clínica</div>
      </div>
      <nav>
        <Link to="/pacientes">Pacientes</Link>
        <Link to="/empleados">Empleados</Link>
        <Link to="/citas">Citas</Link>
        <Link to="/tratamientos">Tratamientos</Link>
        <Link to="/historial-clinico">Historial Clínico</Link>
        
      </nav>
    </header>
  )
}
