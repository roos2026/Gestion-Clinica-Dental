import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import api from '../services/api'

export default function RegistroCita() {
  const [pacientes, setPacientes] = useState([])
  const [doctores, setDoctores] = useState([])
  const [citas, setCitas] = useState([])
  
  const [formData, setFormData] = useState({
    paciente_id: '',
    doctor_id: '',
    fecha_hora: '',
    motivo_consulta: '',
    diagnostico: ''
  })

  useEffect(() => { loadData() }, [])

  const loadData = async () => {
    try {
      const [resPac, resDoc, resCitas] = await Promise.all([
        api.get('/pacientes'),
        api.get('/doctores'),
        api.get('/citas')
      ])
      setPacientes(resPac.data)
      setDoctores(resDoc.data)
      setCitas(resCitas.data)
    } catch (error) {
      console.error("Error cargando datos:", error)
    }
  }

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({ ...prev, [name]: value }))
  }

  const guardar = async (e) => {
    e.preventDefault()
    try {
      await api.post('/citas', formData)
      alert('Cita agendada exitosamente')
      setFormData({
        paciente_id: '',
        doctor_id: '',
        fecha_hora: '',
        motivo_consulta: '',
        diagnostico: ''
      })
      loadData()
    } catch (error) {
      console.error(error)
      alert('Error: ' + (error.response?.data?.detail || error.message))
    }
  }

 const navigate = useNavigate();

 const abrirDetalle = (id) => {
   navigate(`/citas/${id}/detalle`);
 }

  // Helpers para mostrar nombres en la tabla
  const getNombrePaciente = (id) => pacientes.find(p => p.id === id)?.persona.nombre || 'Desconocido'
  const getNombreDoctor = (id) => doctores.find(d => d.id === id)?.persona.nombre || 'Desconocido'

  return (
    <div className="container">
      <h2>Agendar Cita Médica</h2>
      <div className="card">
        <form className="grid" onSubmit={guardar}>
          <div className="form-col">
            <label className="small">Paciente</label>
            <select name="paciente_id" value={formData.paciente_id} onChange={handleChange} required>
              <option value="">-- Seleccione Paciente --</option>
              {pacientes.map(p => (
                <option key={p.id} value={p.id}>{p.persona.nombre} (HC: {p.numero_historial_clinico})</option>
              ))}
            </select>
          </div>
          <div className="form-col">
            <label className="small">Doctor</label>
            <select name="doctor_id" value={formData.doctor_id} onChange={handleChange} required>
              <option value="">-- Seleccione Doctor --</option>
              {doctores.map(d => (
                <option key={d.id} value={d.id}>{d.persona.nombre} - {d.especialidad}</option>
              ))}
            </select>
          </div>
          <div className="form-col">
            <label className="small">Fecha y Hora</label>
            <input type="datetime-local" name="fecha_hora" value={formData.fecha_hora} onChange={handleChange} required />
          </div>
          <div className="form-col">
            <label className="small">Motivo de Consulta</label>
            <textarea name="motivo_consulta" value={formData.motivo_consulta} onChange={handleChange} required />
          </div>
          <div className="form-col">
            <label className="small">Diagnóstico (Opcional)</label>
            <textarea name="diagnostico" value={formData.diagnostico} onChange={handleChange} />
          </div>
          <div className="form-col" style={{ width: '100%', marginTop: '1rem' }}>
            <button className="primary" type="submit">Agendar Cita</button>
          </div>
        </form>
      </div>

      <div className="card" style={{ marginTop: '20px' }}>
        <h3>Citas Programadas</h3>
        <div className="grid">
          {citas.map(c => (
            <div key={c.id} className="card list-item" style={{ cursor: 'pointer' }} onClick={() => abrirDetalle(c.id)}>
              <div>
                <div style={{ fontWeight: 600 }}>
                  {new Date(c.fecha_hora).toLocaleString()}
                </div>
                <div className="meta">
                 <b>Paciente:</b> {getNombrePaciente(c.paciente_id)} <br/>
                  <b>Docotor:</b> {getNombreDoctor(c.doctor_id)}
                </div>
                <div className="small"><b>Motivo de la consulta:</b> {c.motivo_consulta}</div>
                <div className='meta'><b>Diagnóstico:</b> {c.diagnostico || 'Pendiente'}</div>
              </div>
              <div className="actions">
                <button className="secondary">Gestionar / Tratamientos</button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}