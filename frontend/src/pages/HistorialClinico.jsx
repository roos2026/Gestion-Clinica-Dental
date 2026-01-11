import React, { useEffect, useState } from 'react'
import api from '../services/api'

export default function HistorialClinico() {
  const [pacientes, setPacientes] = useState([])
  const [doctores, setDoctores] = useState([])
  const [tratamientos, setTratamientos] = useState([])
  const [selectedPacienteId, setSelectedPacienteId] = useState('')
  const [historial, setHistorial] = useState([])
  const [citaTratamientos, setCitaTratamientos] = useState([])
  const [expandedCitaId, setExpandedCitaId] = useState(null)

  useEffect(() => {
    fetchCatalogos()
  }, [])

  useEffect(() => {
    if (selectedPacienteId) {
      fetchHistorial()
    } else {
      setHistorial([])
      setCitaTratamientos([])
    }
  }, [selectedPacienteId])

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

  async function fetchHistorial() {
    try {
      const [resC, resCT] = await Promise.all([
        api.get('/citas/'),
        api.get('/citatratamientos/')
      ])
      const todas = resC.data || []
      const todosCT = resCT.data || []

      // Filtrar citas por el paciente seleccionado
      const filtradas = todas.filter(c => c.paciente_id === parseInt(selectedPacienteId, 10))
      // Ordenar por fecha descendente
      filtradas.sort((a, b) => new Date(b.fecha_inicio) - new Date(a.fecha_inicio))
      setHistorial(filtradas)
      setCitaTratamientos(todosCT)
    } catch (e) {
      console.error(e)
    }
  }

  const toggleCita = (id) => {
    setExpandedCitaId(expandedCitaId === id ? null : id)
  }

  return (
    <div className="container">
      <h2>Historial Clínico</h2>

      <div className="card">
        <div className="form-col">
          <label>Seleccionar Paciente</label>
          <select
            value={selectedPacienteId}
            onChange={e => setSelectedPacienteId(e.target.value)}
          >
            <option value="">-- Seleccione un paciente --</option>
            {pacientes.map(p => (
              <option key={p.id} value={p.id}>{p.nombre}</option>
            ))}
          </select>
        </div>
      </div>

      <div className="grid" style={{ marginTop: 20 }}>
        {selectedPacienteId && historial.length === 0 && (
          <p style={{ color: '#666' }}>No se encontraron registros para este paciente.</p>
        )}

        {historial.map(cita => {
          const doctor = doctores.find(d => d.id === cita.empleado_id)
          const isExpanded = expandedCitaId === cita.id
          const related = citaTratamientos.filter(ct => ct.cita_id === cita.id)
          const estado = cita.estado || 'Activa'

          return (
            <div 
              key={cita.id} 
              className="card list-item" 
              onClick={() => toggleCita(cita.id)}
              style={{ cursor: 'pointer', border: isExpanded ? '1px solid #0b5fff' : '1px solid #eee' }}
            >
              <div>
                <div style={{ fontWeight: 600, fontSize: '1.1em', marginBottom: 4 }}>
                  Fecha: {new Date(cita.fecha_inicio).toLocaleString()}
                </div>
                <div className="meta">
                  Doctor: <b>{doctor?.nombre || '...'}</b> • Estado: {estado} <span style={{fontSize:'0.8em', color:'#888'}}>(Click para ver detalles)</span>
                </div>

                {isExpanded && (
                  <div style={{ marginTop: 12, padding: 10, backgroundColor: '#f9f9f9', borderRadius: 4, border: '1px solid #eee' }}>
                    <strong style={{ fontSize: '0.9em' }}>Tratamientos y Notas:</strong>
                    {related.length === 0 ? (
                      <p style={{ margin: '5px 0 0', color: '#666', fontSize: '0.9em' }}>No hay tratamientos registrados.</p>
                    ) : (
                      <ul style={{ paddingLeft: 20, marginTop: 5, marginBottom: 0 }}>
                        {related.map(r => {
                          const t = tratamientos.find(x => x.id === r.tratamiento_id)
                          return (
                            <li key={r.id} style={{ marginBottom: 6 }}>
                              <span>{t ? t.nombre : 'Tratamiento'}</span>
                              {r.reseña && (
                                <div style={{ fontStyle: 'italic', color: '#444', fontSize: '0.9em', marginTop: 2 }}>
                                  "{r.reseña}"
                                </div>
                              )}
                            </li>
                          )
                        })}
                      </ul>
                    )}
                  </div>
                )}
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}