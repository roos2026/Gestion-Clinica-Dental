import React, { useEffect, useState } from 'react'
import api from '../services/api'

export default function Citas() {
  const [citas, setCitas] = useState([])
  const [fecha, setFecha] = useState('')
  const [pacienteId, setPacienteId] = useState('')
  const [empleadoId, setEmpleadoId] = useState('')
  const [pacientes, setPacientes] = useState([])
  const [doctores, setDoctores] = useState([])
  const [tratamientos, setTratamientos] = useState([])
  const [modalOpen, setModalOpen] = useState(false)
  const [selectedCitaId, setSelectedCitaId] = useState(null)
  const [tratamientoId, setTratamientoId] = useState('')
  const [resena, setResena] = useState('')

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
      const [resP, resD, resT] = await Promise.all([
        api.get('/pacientes/'),
        api.get('/empleados/'),
        api.get('/tratamientos/')
      ])
      setPacientes(resP.data || [])
      setDoctores((resD.data || []).filter(e => (e.rol || '').toLowerCase() === 'doctor'))
      setTratamientos(resT.data || [])
    } catch (e) {
      console.error(e)
    }
  }

  async function crear(e) {
    e.preventDefault()

    if (!fecha) return alert('Seleccione fecha y hora')
    if (!pacienteId) return alert('Seleccione un paciente')
    if (!empleadoId) return alert('Seleccione un doctor')

    const pId = parseInt(pacienteId, 10)
    const eId = parseInt(empleadoId, 10)

    if (isNaN(pId) || isNaN(eId)) {
      return alert('Seleccione paciente y doctor válidos')
    }

    try {
      await api.post('/citas/', {
        fecha_inicio: fecha,
        paciente_id: pId,
        empleado_id: eId
      })

      setFecha('')
      setPacienteId('')
      setEmpleadoId('')
      fetchCitas()
    } catch (error) {
      console.error(error)
      alert(error.response?.data?.detail || 'Error al crear cita')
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

  function abrirModal(id) {
    setSelectedCitaId(id)
    setTratamientoId('')
    setResena('')
    setModalOpen(true)
  }

  async function guardarTratamiento(e) {
    e.preventDefault()
    try {
      await api.post('/citatratamientos/', {
        cita_id: parseInt(selectedCitaId),
        tratamiento_id: parseInt(tratamientoId),
        reseña: resena
      })
      alert('Tratamiento agregado correctamente')
      setModalOpen(false)
    } catch (error) {
      console.error(error)
      alert('Error al agregar tratamiento')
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
            <select value={pacienteId} onChange={e => setPacienteId(e.target.value)}>
              <option value="">Seleccione...</option>
              {pacientes.map(p => (
                <option key={p.id} value={p.id}>{p.nombre}</option>
              ))}
            </select>
          </div>

          <div className="form-col field-inline">
            <label className="small">Doctor</label>
            <select value={empleadoId} onChange={e => setEmpleadoId(e.target.value)}>
              <option value="">Seleccione...</option>
              {doctores.map(d => (
                <option key={d.id} value={d.id}>{d.nombre}</option>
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
          const paciente = pacientes.find(p => p.id === c.paciente_id)
          const doctor = doctores.find(d => d.id === c.empleado_id)

          return (
            <div key={c.id} className="card list-item">
              <div>
                <div style={{ fontWeight: 600 }}>
                  Fecha: {new Date(c.fecha_inicio).toLocaleString()}
                </div>
                <div className="meta">
                  Paciente: <b>{paciente?.nombre || '...'}</b> • Doctor: <b>{doctor?.nombre || '...'}</b> • Estado: {c.estado}
                </div>
                {c.tratamientos && c.tratamientos.length > 0 && (
                  <div className="meta" style={{ marginTop: 4, color: '#555' }}>
                    Tratamientos: {c.tratamientos.map(t => t.nombre).join(', ')}
                  </div>
                )}
              </div>
              <div className="actions">
                <button onClick={() => abrirModal(c.id)} style={{marginRight: 5}}>+ Tratamiento</button>
                <button className="btn-danger" onClick={() => cancelar(c.id)}>Cancelar</button>
              </div>
            </div>
          )
        })}
      </div>

      {modalOpen && (
        <div style={{
          position: 'fixed', top: 0, left: 0, right: 0, bottom: 0,
          backgroundColor: 'rgba(0,0,0,0.5)', display: 'flex',
          justifyContent: 'center', alignItems: 'center', zIndex: 1000
        }}>
          <div className="card" style={{minWidth: '300px', maxWidth: '500px', backgroundColor: 'white'}}>
            <h3>Agregar Tratamiento (Cita #{selectedCitaId})</h3>
            <form onSubmit={guardarTratamiento}>
              <div className="form-col">
                <label>Tratamiento</label>
                <select value={tratamientoId} onChange={e => setTratamientoId(e.target.value)} required>
                  <option value="">Seleccione...</option>
                  {tratamientos.map(t => (
                    <option key={t.id} value={t.id}>{t.nombre} (${t.costo})</option>
                  ))}
                </select>
              </div>
              <div className="form-col" style={{marginTop: 10}}>
                <label>Reseña</label>
                <input value={resena} onChange={e => setResena(e.target.value)} placeholder="Observaciones..." />
              </div>
              <div className="row" style={{marginTop: 20, justifyContent: 'flex-end'}}>
                <button type="button" onClick={() => setModalOpen(false)} style={{marginRight: 10}}>Cerrar</button>
                <button className="primary">Guardar</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  )
}