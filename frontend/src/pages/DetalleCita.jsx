import React, { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import api from '../services/api'

export default function DetalleCita() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [cita, setCita] = useState(null)
  const [tratamientos, setTratamientos] = useState([])
  const [historial, setHistorial] = useState([])
  const [citaTratamientos, setCitaTratamientos] = useState([])
  const [isEditing, setIsEditing] = useState(false)
  const [editForm, setEditForm] = useState({
    fecha_hora: '',
    motivo_consulta: '',
    diagnostico: ''
  })
  
  const [formTratamiento, setFormTratamiento] = useState({
    tratamiento_id: ''
  })

  useEffect(() => {
    if (id) cargarDetalles()
  }, [id])

  const cargarDetalles = async () => {
    try {
      // 1. Cargar tratamientos, citas y relaciones cita-tratamiento
      const [resTratamientos, resCitas, resCitaTratamientos] = await Promise.all([
        api.get('/tratamientos/'),
        api.get('/citas/'),
        api.get('/citatratamientos/')
      ])
      setTratamientos(resTratamientos.data)
      setCitaTratamientos(resCitaTratamientos.data)
      
      const citaEncontrada = resCitas.data.find(c => c.id === parseInt(id))
      
      if (citaEncontrada) {
        setCita(citaEncontrada)
        setEditForm({
          fecha_hora: citaEncontrada.fecha_hora ? citaEncontrada.fecha_hora.slice(0, 16) : '',
          motivo_consulta: citaEncontrada.motivo_consulta,
          diagnostico: citaEncontrada.diagnostico || ''
        })
        // 3. Cargar historial del paciente
        // Reutilizamos las citas cargadas ya que no existe endpoint de historial por paciente en el backend actual
        setHistorial(resCitas.data.filter(c => c.paciente_id === citaEncontrada.paciente_id && c.id !== parseInt(id)))
      }
    } catch (error) {
      console.error("Error cargando detalles:", error)
    }
  }

  const handleTratamientoChange = (e) => {
    const { name, value } = e.target
    setFormTratamiento(prev => ({ ...prev, [name]: value }))
  }

  const handleEditChange = (e) => {
    const { name, value } = e.target
    setEditForm(prev => ({ ...prev, [name]: value }))
  }

  const actualizarCita = async (e) => {
    e.preventDefault()
    try {
      await api.put(`/citas/${id}`, {
        ...editForm,
        paciente_id: cita.paciente?.id || cita.paciente_id,
        doctor_id: cita.doctor?.id || cita.doctor_id
      })
      alert('Cita actualizada correctamente')
      setIsEditing(false)
      cargarDetalles()
    } catch (error) {
      console.error(error)
      alert('Error al actualizar la cita')
    }
  }

  const eliminarCita = async () => {
    if (!window.confirm('¿Estás seguro de que deseas eliminar esta cita?')) return

    try {
      await api.delete(`/citas/${id}`)
      alert('Cita eliminada correctamente')
      navigate('/citas')
    } catch (error) {
      console.error(error)
      alert('Error al eliminar la cita')
    }
  }

  const asignarTratamiento = async (e) => {
    e.preventDefault()
    try {
      // Corregido: El endpoint en el backend es /citatratamientos y espera cita_id y tratamiento_id
      await api.post('/citatratamientos/', {
        cita_id: parseInt(id),
        tratamiento_id: parseInt(formTratamiento.tratamiento_id)
      })
      alert('Tratamiento asignado correctamente')
      setFormTratamiento({ tratamiento_id: '' })
      cargarDetalles()
    } catch (error) {
      console.error(error)
      alert('Error asignando tratamiento')
    }
  }

  if (!cita) return <div className="container">Cargando información de la cita...</div>

  // Filtramos los tratamientos que pertenecen a la cita actual para mostrarlos en la columna izquierda
  const tratamientosActuales = citaTratamientos.filter(ct => ct.cita_id === parseInt(id))

  return (
    <div className="container">
      <h2>Gestión de Cita #{id}</h2>
      
      <div className="card mb-4">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <h3>Información de la Consulta</h3>
          {!isEditing && (
            <div style={{ display: 'flex', gap: '10px' }}>
              <button onClick={() => setIsEditing(true)} className="secondary">
                Editar
              </button>
              <button onClick={eliminarCita} style={{ backgroundColor: '#dc3545', color: 'white', border: 'none', padding: '10px 20px', borderRadius: '4px', cursor: 'pointer' }}>
                Eliminar
              </button>
            </div>
          )}
        </div>

        {isEditing ? (
          <form onSubmit={actualizarCita} className="grid" style={{ marginTop: '1rem' }}>
            <div className="form-col">
              <label className="small">Fecha y Hora</label>
              <input 
                type="datetime-local" 
                name="fecha_hora" 
                value={editForm.fecha_hora} 
                onChange={handleEditChange} 
                required 
              />
            </div>
            <div className="form-col">
              <label className="small">Motivo</label>
              <input 
                type="text" 
                name="motivo_consulta" 
                value={editForm.motivo_consulta} 
                onChange={handleEditChange} 
                required 
              />
            </div>
            <div className="form-col">
              <label className="small">Diagnóstico</label>
              <textarea 
                name="diagnostico" 
                value={editForm.diagnostico} 
                onChange={handleEditChange} 
                rows="2"
                className="textarea"
              />
            </div>
            <div className="form-col" style={{ flexDirection: 'row', gap: '10px', alignItems: 'flex-end' }}>
              <button type="submit" className="primary">Guardar</button>
              <button type="button" onClick={() => setIsEditing(false)} className="secondary">Cancelar</button>
            </div>
          </form>
        ) : (
          <>
            <p><strong>Fecha:</strong> {new Date(cita.fecha_hora).toLocaleString()}</p>
            <p><strong>Motivo:</strong> {cita.motivo_consulta}</p>
            <p><strong>Diagnóstico:</strong> {cita.diagnostico || 'Pendiente'}</p>
          </>
        )}
      </div>

      <div className="row" style={{ display: 'flex', gap: '20px', flexWrap: 'wrap' }}>
        
        {/* Columna Izquierda: Asignar Tratamiento */}
        <div className="card" style={{ flex: 1, minWidth: '300px' }}>
          <h3>Asignar Tratamiento</h3>
          <form className="grid" onSubmit={asignarTratamiento}>
            <div className="form-col">
              <label className="small">Tratamiento</label>
              <select name="tratamiento_id" value={formTratamiento.tratamiento_id} onChange={handleTratamientoChange} required>
                <option value="">-- Seleccione --</option>
                {tratamientos.map(t => (
                  <option key={t.id} value={t.id}>{t.nombre} (${t.costo})</option>
                ))}
              </select>
            </div>
            <button className="primary" type="submit">Agregar a la Cita</button>
          </form>

          {/* Mostrar tratamientos asignados a la cita actual */}
          {tratamientosActuales.length > 0 && (
            <div style={{ marginTop: '20px', borderTop: '1px solid #eee', paddingTop: '15px' }}>
              <h4>Tratamientos en esta Cita</h4>
              <ul style={{ paddingLeft: '20px' }}>
                {tratamientosActuales.map(ct => {
                  const t = tratamientos.find(item => item.id === ct.tratamiento_id)
                  return (
                    <li key={ct.id || ct.tratamiento_id}>
                      {t ? t.nombre : 'Cargando...'} 
                      {t && <span> (${t.costo})</span>}
                    </li>
                  )
                })}
              </ul>
            </div>
          )}
        </div>

        {/* Columna Derecha: Historial Clínico */}
        <div className="card" style={{ flex: 1, minWidth: '300px' }}>
          <h3>Historial Clínico del Paciente</h3>
          {historial.length === 0 ? (
            <p>No hay citas previas registradas.</p>
          ) : (
            <ul style={{ listStyle: 'none', padding: 0 }}>
              {historial.map(h => {
                const tratamientosAsignados = citaTratamientos.filter(ct => ct.cita_id === h.id)
                return (
                  <li key={h.id} style={{ borderBottom: '1px solid #eee', padding: '10px 0' }}>
                    <strong>{new Date(h.fecha_hora).toLocaleDateString()}</strong>
                    <br/>
                    <span className="small">{h.motivo_consulta}</span>
                    {tratamientosAsignados.length > 0 && (
                      <div style={{ marginTop: '5px' }}>
                        <small><strong>Tratamientos:</strong></small>
                        <ul style={{ paddingLeft: '20px', margin: '0', fontSize: '0.85em' }}>
                          {tratamientosAsignados.map(ct => {
                            const t = tratamientos.find(item => item.id === ct.tratamiento_id)
                            return (
                              <li key={ct.id}>
                                {t ? t.nombre : 'Tratamiento'}
                                {t && <span> (${t.costo})</span>}
                              </li>
                            )
                          })}
                        </ul>
                      </div>
                    )}
                  </li>
                )
              })}
            </ul>
          )}
        </div>
      </div>
    </div>
  )
}