import React, { useEffect, useState } from 'react'
import api from '../services/api'

export default function Tratamientos(){
  const [items, setItems] = useState([])
  const [nombre, setNombre] = useState('')
  const [costo, setCosto] = useState('')
  const [duracion, setDuracion] = useState('')
  const [id, setId] = useState('')

  useEffect(()=>{ load() }, [])
  async function load(){
    const res = await api.get('/tratamientos/')
    setItems(res.data || [])
  }
  async function guardar(e){
    e.preventDefault()
    try {
      const payload = { nombre, costo: Number(costo), duracion: Number(duracion) }
      if (id) {
        await api.put(`/tratamientos/${id}`, payload)
      } else {
        await api.post('/tratamientos/', payload)
      }
      limpiar()
      load()
    } catch (error) {
      console.error(error)
      alert('Error al guardar tratamiento')
    }
  }

  function editar(item) {
    setId(item.id)
    setNombre(item.nombre)
    setCosto(item.costo)
    setDuracion(item.duracion)
  }

  function limpiar() {
    setId('')
    setNombre('')
    setCosto('')
    setDuracion('')
  }

  async function eliminar(id){
    if(!confirm('Eliminar tratamiento?')) return
    try {
      await api.delete(`/tratamientos/${id}`)
      load()
    } catch (e) {
      console.error(e)
      alert('Error al eliminar')
    }
  }
  return (
    <div className="container">
      <h2>Tratamientos</h2>
      <div className="card">
        <form className="row" onSubmit={guardar}>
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
            <button className="primary">{id ? 'Actualizar' : 'Crear'}</button>
            {id && <button type="button" onClick={limpiar} style={{marginLeft: 10}}>Cancelar</button>}
          </div>
        </form>
      </div>

      <div className="grid" style={{marginTop:12}}>
        {items.map(t=> (
          <div key={t.id} className="card list-item">
            <div>
              <div style={{fontWeight:600}}>Nombre: {t.nombre}</div>
              <div className="meta">Costo: ${t.costo} • Duración: {t.duracion} min</div>
            </div>
            <div className="actions">
              <button onClick={()=>editar(t)}>Editar</button>
              <button className="btn-danger" onClick={()=>eliminar(t.id)}>Eliminar</button>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
