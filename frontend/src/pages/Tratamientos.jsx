import React, { useEffect, useState } from 'react'
import api from '../services/api'

export default function Tratamientos(){
  const [items, setItems] = useState([])
  const [nombre, setNombre] = useState('')
  const [costo, setCosto] = useState('')
  const [duracion, setDuracion] = useState('')

  useEffect(()=>{ load() }, [])
  async function load(){
    const res = await api.get('/tratamientos/')
    setItems(res.data || [])
  }
  async function crear(e){
    e.preventDefault()
    await api.post('/tratamientos/', { nombre, costo: Number(costo), duracion: Number(duracion) })
    setNombre('')
    setCosto('')
    setDuracion('')
    load()
  }
  async function eliminar(id){
    if(!confirm('Eliminar tratamiento?')) return
    await api.delete(`/tratamientos/${id}`)
    load()
  }
  return (
    <div className="container">
      <h2>Tratamientos</h2>
      <div className="card">
        <form className="row" onSubmit={crear}>
          <div className="form-col field-inline">
            <label className="small">Nombre</label>
            <input placeholder="Nombre" value={nombre} onChange={e=>setNombre(e.target.value)} />
          </div>
          <div className="form-col field-inline">
            <label className="small">Costo</label>
            <input placeholder="Costo" value={costo} onChange={e=>setCosto(e.target.value)} />
          </div>
          <div className="form-col field-inline">
            <label className="small">Duración (min)</label>
            <input placeholder="Duración" value={duracion} onChange={e=>setDuracion(e.target.value)} />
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
              <div className="meta">Costo: ${i.costo} • Duración: {i.duracion} min</div>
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
