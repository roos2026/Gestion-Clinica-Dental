import React, { useEffect, useState } from 'react'
import api from '../services/api'

export default function CitaTratamientos() {
  const [items, setItems] = useState([])
  const [citaId, setCitaId] = useState('')
  const [tratamientoId, setTratamientoId] = useState('')
  const [resena, setResena] = useState('')
  
  const [citas, setCitas] = useState([])
  const [tratamientos, setTratamientos] = useState([])
  const [pacientes, setPacientes] = useState([])

  useEffect(() => {
    load()
    loadCatalogos()
  }, [])

  async function load() {
    try {
      const res = await api.get('/citatratamientos/')
      setItems(res.data || [])
    } catch (e) {
      console.error(e)
    }
  }

  async function loadCatalogos() {
    try {
      const [resC, resT, resP] = await Promise.all([
        api.get('/citas/'),
        api.get('/tratamientos/'),
        api.get('/pacientes/')
      ])
      setCitas(resC.data || [])
      setTratamientos(resT.data || [])
      setPacientes(resP.data || [])
    } catch (e) {
      console.error(e)
    }
  }

  async function crear(e) {
    e.preventDefault()
    if (!citaId || !tratamientoId) return alert('Seleccione cita y tratamiento')

    try {
      await api.post('/citatratamientos/', {
        cita_id: parseInt(citaId),
        tratamiento_id: parseInt(tratamientoId),
        reseña: resena
      })
      setCitaId('')
      setTratamientoId('')
      setResena('')
      load()
    } catch (error) {
      console.error(error)
      alert('Error al asignar tratamiento')
    }
  }

  async function eliminar(id) {
    if (!confirm('¿Eliminar asignación?')) return
    try {
      await api.delete(`/citatratamientos/${id}`)
      load()
    } catch (e) {
      console.error(e)
      alert('Error al eliminar')
    }
  }

  const getCitaInfo = (id) => {
    const c = citas.find(x => x.id === id)
    if (!c) return `ID: ${id}`
    const p = pacientes.find(x => x.id === c.paciente_id)
    return `${new Date(c.fecha_inicio).toLocaleString()} - ${p ? p.nombre : '...'}`
  }

  const getTratamientoInfo = (id) => {
    const t = tratamientos.find(x => x.id === id)
    return t ? `${t.nombre} ($${t.costo})` : `ID: ${id}`
  }

  return (
    <div className="container">
      <h2>Asignar Tratamientos</h2>
      <div className="card">
        <form className="row" onSubmit={crear}>
          <div className="form-col field-inline">
            <label className="small">Cita</label>
            <select value={citaId} onChange={e => setCitaId(e.target.value)}>
              <option value="">Seleccione Cita...</option>
              {citas.map(c => {
                 const p = pacientes.find(x => x.id === c.paciente_id)
                 return (
                   <option key={c.id} value={c.id}>
                     [{c.id}] {new Date(c.fecha_inicio).toLocaleString()} - {p?.nombre || '...'}
                   </option>
                 )
              })}
            </select>
          </div>
          <div className="form-col field-inline">
            <label className="small">Tratamiento</label>
            <select value={tratamientoId} onChange={e => setTratamientoId(e.target.value)}>
              <option value="">Seleccione Tratamiento...</option>
              {tratamientos.map(t => (
                <option key={t.id} value={t.id}> [{t.id}] {t.nombre} - ${t.costo}</option>
              ))}
            </select>
          </div>
          <div className="form-col field-inline">
            <label className="small">Reseña</label>
            <input placeholder="Reseña" value={resena} onChange={e => setResena(e.target.value)} />
          </div>
          <div className="form-col" style={{alignSelf:'end'}}>
            <button className="primary">Asignar</button>
          </div>
        </form>
      </div>

      <div className="grid" style={{marginTop:12}}>
        {items.map((item) => (
          <div key={item.id} className="card list-item">
            <div>
              <div style={{fontWeight:600}}>Cita: {getCitaInfo(item.cita_id)}</div>
              <div className="meta">Tratamiento: {getTratamientoInfo(item.tratamiento_id)}</div>
              <div className="meta">Reseña: {item.reseña}</div>
            </div>
            <div className="actions">
              <button className="btn-danger" onClick={() => eliminar(item.id)}>Eliminar</button>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}