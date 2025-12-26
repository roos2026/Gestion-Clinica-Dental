import React, { useEffect, useState } from 'react'
import api from '../services/api'

export default function Citas(){
  const [citas, setCitas] = useState([])
  const [fecha, setFecha] = useState('')
  const [pacienteId, setPacienteId] = useState('')
  const [doctorId, setDoctorId] = useState('')
  const [tratamientosIds, setTratamientosIds] = useState([])

  useEffect(()=>{ fetchCitas() }, [])
  async function fetchCitas(){
    const res = await api.get('/citas/')
    setCitas(res.data || [])
  }
  async function crear(e){
    e.preventDefault()
    await api.post('/citas/', {
      fecha_inicio: fecha,
      paciente_id: Number(pacienteId),
      doctor_id: Number(doctorId),
      tratamientos_ids: []
    })
    setFecha('')
    setPacienteId('')
    setDoctorId('')
    fetchCitas()
  }
  async function cancelar(id){
    if(!confirm('Cancelar cita?')) return
    await api.delete(`/citas/${id}`)
    fetchCitas()
  }
  return (
    <div className="container">
      <h2>Citas</h2>
      <div className="card">
        <form className="row" onSubmit={crear}>
          <div className="form-col field-inline">
            <label className="small">Fecha y hora</label>
            <input type="datetime-local" value={fecha} onChange={e=>setFecha(e.target.value)} />
          </div>
          <div className="form-col field-inline">
            <label className="small">Paciente ID</label>
            <input placeholder="Paciente ID" value={pacienteId} onChange={e=>setPacienteId(e.target.value)} />
          </div>
          <div className="form-col field-inline">
            <label className="small">Doctor ID</label>
            <input placeholder="Doctor ID" value={doctorId} onChange={e=>setDoctorId(e.target.value)} />
          </div>
          <div className="form-col" style={{alignSelf:'end'}}>
            <button className="primary">Crear</button>
          </div>
        </form>
      </div>
      <div className="grid" style={{marginTop:12}}>
        {citas.map(c=> (
          <div key={c.id} className="card list-item">
            <div>
              <div style={{fontWeight:600}}>{c.fecha_inicio}</div>
              <div className="meta">Paciente {c.paciente_id} • Estado: {c.estado}</div>
            </div>
            <div className="actions">
              <button className="ghost" onClick={()=>alert('Editar cita no implementado')}>Editar</button>
              <button className="btn-danger" onClick={()=>cancelar(c.id)}>Cancelar</button>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
