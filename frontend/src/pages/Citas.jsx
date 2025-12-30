import React, { useEffect, useState } from 'react'
import api from '../services/api'

export default function Citas() {
  const [citas, setCitas] = useState([])
  const [fecha, setFecha] = useState('')
  const [pacienteId, setPacienteId] = useState('')
  const [empleadoId, setEmpleadoId] = useState('')
  const [pacientes, setPacientes] = useState([])
  const [doctores, setDoctores] = useState([])

  useEffect(() => {
    fetchCitas()
    fetchCatalogos()
  }, [])

  async function fetchCitas() {
    try {
      const res = await api.get('/citas/')
      setCitas(res.data || [])
    } catch (e) {
      console.error(e)
    }
  }

  async function fetchCatalogos() {
    try {
      const [resP, resD] = await Promise.all([
        api.get('/pacientes/'),
        api.get('/empleados/')
      ])
      
      setPacientes(resP.data || [])
      setDoctores(
        (resD.data || []).filter(e =>
          (e.rol || '').toLowerCase().includes('doctor')
        )
      )
    } catch (e) {
      console.error(e)
    }
  }

  async function crear(e) {
    e.preventDefault()

    if (!fecha) return alert('Seleccione fecha y hora')
    if (!pacienteId) return alert('Seleccione un paciente')
    if (!empleadoId) return alert('Seleccione un doctor')

const pId = parseInt(pacienteId, 10);
const eId = parseInt(empleadoId, 10);

if (isNaN(pId) || isNa(eId)) {
  return alert('Seleccione paciente y doctor válidos');
}
    try {
      await api.post('/citas/', {
        fecha_inicio: new Date(fecha).toISOString(),
        paciente_id: pId,
        empleado_id: eId
      })

      setFecha('')
      setPacienteId('')
      setEmpleadoId('')
      fetchCitas()
    } catch (error) {
      console.error(error)
      alert(
        error.response?.data?.detail
          ? JSON.stringify(error.response.data.detail)
          : 'Error al crear cita'
      )
    }
  }

  async function cancelar(id) {
    if (!confirm('¿Cancelar cita?')) return
    try {
      await api.delete(`/citas/${id}`)
      fetchCitas()
    } catch (e) {
      alert('Error al cancelar cita')
    }
  }

  return (
    <div className="container">
      <h2>Citas</h2>

      <div className="card">
        <form className="row" onSubmit={crear}>
          <div className="form-col field-inline">
            <label className="small">Fecha y hora</label>
            <input
              type="datetime-local"
              value={fecha}
              onChange={e => setFecha(e.target.value)}
            />
          </div>

          <div className="form-col field-inline">
            <label className="small">Paciente</label>
            <select
              value={pacienteId}
              onChange={e => setPacienteId(e.target.value)}
            >
              <option value="">Seleccione...</option>
              {pacientes.map(p => (
                <option key={p.id} value={p.id}>
                  {p.nombre}
                </option>
              ))}
            </select>
          </div>

          <div className="form-col field-inline">
            <label className="small">Doctor</label>
            <select
              value={empleadoId}
              onChange={e => setEmpleadoId(e.target.value)}
            >
              <option value="">Seleccione...</option>
              {doctores.map(d => (
                <option key={d.id} value={d.id}>
                  {d.nombre}
                </option>
              ))}
            </select>
          </div>

          <div className="form-col" style={{ alignSelf: 'end' }}>
            <button className="primary">Crear</button>
          </div>
        </form>
      </div>

      <div className="grid" style={{ marginTop: 12 }}>
        {citas.map(c => {
          const paciente = c.paciente || pacientes.find(p => p.id === c.paciente_id)
          const doctor = c.empleado || doctores.find(d => d.id === c.empleado_id)

          return (
            <div key={c.id} className="card list-item">
              <div>
                <div style={{ fontWeight: 600 }}>
                  {new Date(c.fecha_inicio).toLocaleString()}
                </div>
                <div className="meta">
                  Paciente: <b>{paciente?.nombre || '...'}</b> • Doctor:{' '}
                  <b>{doctor?.nombre || '...'}</b> • Estado: {c.estado}
                </div>
              </div>

              <div className="actions">
                <button
                  className="btn-danger"
                  onClick={() => cancelar(c.id)}
                >
                  Cancelar
                </button>
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}
