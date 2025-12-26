import React, { useEffect, useState } from 'react'
import api from '../services/api'

export default function Pacientes(){
  const [pacientes, setPacientes] = useState([])
  const [nombre, setNombre] = useState('')
  const [telefono, setTelefono] = useState('')
  const [fechaNacimiento, setFechaNacimiento] = useState('')

  useEffect(()=>{
    fetchPacientes()
  },[])

  async function fetchPacientes(){
    const res = await api.get('/pacientes/')
    setPacientes(res.data || [])
  }

  async function crear(e){
    e.preventDefault()
    await api.post('/pacientes/', {
      nombre,
      telefono,
      fecha_nacimiento: fechaNacimiento
    })
    setNombre('')
    setTelefono('')
    setFechaNacimiento('')
    fetchPacientes()
  }
  async function eliminar(id){
    if(!confirm('Eliminar paciente?')) return
    await api.delete(`/pacientes/${id}`)
    fetchPacientes()
  }

  return (
    <div>
      <h2>Pacientes</h2>
      <div className="card">
        <form className="row" onSubmit={crear}>
          <div className="form-col field-inline">
            <label className="small">Nombre</label>
            <input placeholder="Nombre" value={nombre} onChange={e=>setNombre(e.target.value)} />
          </div>
          <div className="form-col field-inline">
            <label className="small">Teléfono</label>
            <input placeholder="Teléfono" value={telefono} onChange={e=>setTelefono(e.target.value)} />
          </div>
          <div className="form-col field-inline">
            <label className="small">Fecha nacimiento</label>
            <input type="date" value={fechaNacimiento} onChange={e=>setFechaNacimiento(e.target.value)} />
          </div>
          <div className="form-col" style={{alignSelf:'end'}}>
            <button className="primary">Crear</button>
          </div>
        </form>
      </div>

      <div className="grid" style={{marginTop:12}}>
        {pacientes.map(p => (
          <div key={p.id} className="card list-item">
            <div>
              <div style={{fontWeight:600}}>{p.nombre}</div>
              <div className="meta">{p.fecha_nacimiento} • {p.telefono}</div>
            </div>
            <div className="actions">
              <button className="ghost" onClick={()=>alert('Editar paciente no implementado')}>Editar</button>
              <button className="btn-danger" onClick={()=>eliminar(p.id)}>Eliminar</button>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
