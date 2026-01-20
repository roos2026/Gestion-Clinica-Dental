import React, { useState, useEffect } from 'react'
import { useParams } from 'react-router-dom'
import api from '../services/api'

export default function DetalleCita() {
  const { id } = useParams()
  const [cita, setCita] = useState(null)
  const [tratamientos, setTratamientos] = useState([])
  const [historial, setHistorial] = useState([])
  
  const [formTratamiento, setFormTratamiento] = useState({
    tratamiento_id: '',
    observaciones: ''
  })

  useEffect(() => {
    if (id) cargarDetalles()
  }, [id])

  const cargarDetalles = async () => {
    try {
      // 1. Cargar tratamientos disponibles
      const resTratamientos = await api.get('/tratamientos')
      setTratamientos(resTratamientos.data)

      // 2. Cargar datos de la cita (necesitamos un endpoint GET /citas/{id} que devuelva el objeto completo)
      // Asumimos que existe o usamos la lista para filtrar si no hay endpoint individual expuesto en el router actual
      // El router actual tiene GET /citas (lista) pero no GET /citas/{id} explícito en el código previo, 
      // pero es buena práctica tenerlo. Si no, filtraremos de la lista.
      // *Nota: En el router backend proporcionado NO estaba GET /{id}, así que usaré la lista para buscarlo por ahora*
      const resCitas = await api.get('/citas')
      const citaEncontrada = resCitas.data.find(c => c.id === parseInt(id))
      
      if (citaEncontrada) {
        setCita(citaEncontrada)
        // 3. Cargar historial del paciente
        const resHistorial = await api.get(`/citas/paciente/${citaEncontrada.paciente_id}`)
        // Filtramos para no mostrar la cita actual en el historial pasado si se desea
        setHistorial(resHistorial.data.filter(c => c.id !== parseInt(id)))
      }
    } catch (error) {
      console.error("Error cargando detalles:", error)
    }
  }

  const handleTratamientoChange = (e) => {
    const { name, value } = e.target
    setFormTratamiento(prev => ({ ...prev, [name]: value }))
  }

  const asignarTratamiento = async (e) => {
    e.preventDefault()
    try {
      await api.post(`/citas/${id}/tratamientos`, formTratamiento)
      alert('Tratamiento asignado correctamente')
      setFormTratamiento({ tratamiento_id: '', observaciones: '' })
    } catch (error) {
      console.error(error)
      alert('Error asignando tratamiento')
    }
  }

  if (!cita) return <div className="container">Cargando información de la cita...</div>

  return (
    <div className="container">
      <h2>Gestión de Cita #{id}</h2>
      
      <div className="card mb-4">
        <h3>Información de la Consulta</h3>
        <p><strong>Fecha:</strong> {new Date(cita.fecha_hora).toLocaleString()}</p>
        <p><strong>Motivo:</strong> {cita.motivo_consulta}</p>
        <p><strong>Diagnóstico:</strong> {cita.diagnostico || 'Pendiente'}</p>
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
            <div className="form-col">
              <label className="small">Observaciones / Dosis</label>
              <textarea name="observaciones" value={formTratamiento.observaciones} onChange={handleTratamientoChange} rows="3"></textarea>
            </div>
            <button className="primary" type="submit">Agregar a la Cita</button>
          </form>
        </div>

        {/* Columna Derecha: Historial Clínico */}
        <div className="card" style={{ flex: 1, minWidth: '300px' }}>
          <h3>Historial Clínico del Paciente</h3>
          {historial.length === 0 ? (
            <p>No hay citas previas registradas.</p>
          ) : (
            <ul style={{ listStyle: 'none', padding: 0 }}>
              {historial.map(h => (
                <li key={h.id} style={{ borderBottom: '1px solid #eee', padding: '10px 0' }}>
                  <strong>{new Date(h.fecha_hora).toLocaleDateString()}</strong>
                  <br/>
                  <span className="small">{h.motivo_consulta}</span>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>
    </div>
  )
}