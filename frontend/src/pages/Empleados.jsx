import React, { useEffect, useState } from 'react'
import api from '../services/api'

export default function Empleados(){
  const [items, setItems] = useState([])
  const [nombre, setNombre] = useState('')
  const [rol, setRol] = useState('')
  const [salario, setSalario] = useState('')
  const [telefono, setTelefono] = useState('')

  useEffect(()=>{ load() }, [])
  async function load(){
    const res = await api.get('/empleados/')
    setItems(res.data || [])
  }
  async function crear(e){
    e.preventDefault()
    await api.post('/empleados/', { nombre, rol, salario: Number(salario), telefono })
    setNombre('')
    setRol('')
    setSalario('')
    setTelefono('')
    load()
  }
  async function eliminar(id){
    if(!confirm('Eliminar empleado?')) return
    await api.delete(`/empleados/${id}`)
    load()
  }
  return (
    <div className="container">
      <h2>Empleados</h2>
      <div className="card">
        <form className="row" onSubmit={crear}>
          <div className="form-col field-inline">
            <label className="small">Nombre</label>
            <input placeholder="Nombre" value={nombre} onChange={e=>setNombre(e.target.value)} />
          </div>
          <div className="form-col field-inline">
            <label className="small">Rol</label>
            <input placeholder="Rol" value={rol} onChange={e=>setRol(e.target.value)} />
          </div>
          <div className="form-col field-inline">
            <label className="small">Salario</label>
            <input placeholder="Salario" value={salario} onChange={e=>setSalario(e.target.value)} />
          </div>
          <div className="form-col field-inline">
            <label className="small">Teléfono</label>
            <input placeholder="Teléfono" value={telefono} onChange={e=>setTelefono(e.target.value)} />
          </div>
          <div className="form-col" style={{alignSelf:'end'}}>
            <button className="primary">Crear</button>
          </div>
        </form>
      </div>

      <div className="grid" style={{marginTop:12}}>
        {items.map(i=> (
          <div key={i.id} className="card list-item">
            <div>
              <div style={{fontWeight:600}}>{i.nombre}</div>
              <div className="meta">{i.rol} • ${i.salario} • {i.telefono}</div>
            </div>
            <div className="actions">
              <button className="ghost" onClick={()=>alert('Edición rápida no implementada')}>Editar</button>
              <button className="btn-danger" onClick={()=>eliminar(i.id)}>Eliminar</button>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
