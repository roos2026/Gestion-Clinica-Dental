import React, { useEffect, useState } from 'react'
import api from '../services/api'

export default function Pacientes(){
  const [pacientes, setPacientes] = useState([])
  const [nombre, setNombre] = useState('')
  const [telefono, setTelefono] = useState('')
  const [fechaNacimiento, setFechaNacimiento] = useState('')
  const [id, setId] = useState('')

  useEffect(()=>{
    fetchPacientes()
  },[])

  async function fetchPacientes(){
    const res = await api.get('/pacientes/')
    setPacientes(res.data || [])
  }

  async function guardar(e){
    e.preventDefault()
    try {
      const payload = {
        nombre,
        telefono,
        fecha_nacimiento: fechaNacimiento
      }
      if (id) {
        await api.put(`/pacientes/${id}`, payload)
      } else {
        await api.post('/pacientes/', payload)
      }
      limpiar()
      fetchPacientes()
    } catch (error) {
      console.error(error)
      alert('Error al guardar paciente')
    }
  }

  function editar(p) {
    setId(p.id)
    setNombre(p.nombre)
    setTelefono(p.telefono)
    setFechaNacimiento(p.fecha_nacimiento ? p.fecha_nacimiento.split('T')[0] : '')
  }

  function limpiar() {
    setId('')
    setNombre('')
    setTelefono('')
    setFechaNacimiento('')
  }

  async function eliminar(id){
    if(!confirm('Eliminar paciente?')) return
    try {
      await api.delete(`/pacientes/${id}`)
      fetchPacientes()
    } catch (e) {
      console.error(e)
      alert('Error al eliminar')
    }
  }

  return (
    <div className="container">
      <h2>Pacientes</h2>
      <div className="card">
        <form className="row" onSubmit={guardar}>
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
            <button className="primary">{id ? 'Actualizar' : 'Crear'}</button>
            {id && <button type="button" onClick={limpiar} style={{marginLeft: 10}}>Cancelar</button>}
          </div>
        </form>
      </div>

      <div className="grid" style={{marginTop:12}}>
        {pacientes.map(p => (
          <div key={p.id} className="card list-item">
            <div>
              <div style={{fontWeight:600}}>Nombre: {p.nombre}</div>
              <div className="meta">Fecha Nac: {p.fecha_nacimiento} • Teléfono: {p.telefono}</div>
            </div>
            <div className="actions">
              <button onClick={()=>editar(p)}>Editar</button>
              <button className="btn-danger" onClick={()=>eliminar(p.id)}>Eliminar</button>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
