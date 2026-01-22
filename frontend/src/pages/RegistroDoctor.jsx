import React, { useState, useEffect } from 'react'
import api from '../services/api'

export default function RegistroDoctor() {
  const [personas, setPersonas] = useState([])
  const [doctores, setDoctores] = useState([])
  const [editingId, setEditingId] = useState(null)
  const [formData, setFormData] = useState({
    persona_id: '',
    especialidad: '',
    licencia_medica: '',
    fecha_ingreso: new Date().toISOString().split('T')[0]
  })

  useEffect(() => { loadData() }, [])

  const loadData = async () => {
    try {
      const [resPersonas, resDoctores] = await Promise.all([
        api.get('/personas'),
        api.get('/doctores')
      ])
      setPersonas(resPersonas.data)
      setDoctores(resDoctores.data)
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
      if (editingId) {
        await api.put(`/doctores/${editingId}`, formData)
        alert('Doctor actualizado exitosamente')
      } else {
        await api.post('/doctores', formData)
        alert('Doctor registrado exitosamente')
      }
      limpiar()
      loadData()
    } catch (error) {
      console.error(error)
      alert('Error: ' + (error.response?.data?.detail || error.message))
    }
  }

  const limpiar = () => {
    setEditingId(null)
    setFormData({
      persona_id: '',
      especialidad: '',
      licencia_medica: '',
      fecha_ingreso: new Date().toISOString().split('T')[0]
    })
  }

  const editar = (doctor) => {
    setEditingId(doctor.id)
    setFormData({
      persona_id: doctor.persona.id,
      especialidad: doctor.especialidad,
      licencia_medica: doctor.licencia_medica,
      fecha_ingreso: doctor.fecha_ingreso
    })
  }

  const eliminar = async (id) => {
    if (!confirm('¿Está seguro de eliminar este doctor?')) return
    try {
      await api.delete(`/doctores/${id}`)
      loadData()
    } catch (error) {
      console.error(error)
      alert('Error al eliminar')
    }
  }

  return (
    <div className="container">
      <h2>Registro de Doctores</h2>
      <div className="card">
        <form className="grid" onSubmit={guardar}>
          <div className="form-col">
            <label className="small">Seleccionar Persona</label>
            <select name="persona_id" value={formData.persona_id} onChange={handleChange} required>
              <option value="">-- Seleccione una persona --</option>
              {personas.map(p => (
                <option key={p.id} value={p.id}>{p.nombre} - {p.documento_numero}</option>
              ))}
            </select>
          </div>
          <div className="form-col">
            <label className="small">Especialidad</label>
            <input name="especialidad" value={formData.especialidad} onChange={handleChange} required />
          </div>
          <div className="form-col">
            <label className="small">Licencia Médica</label>
            <input name="licencia_medica" value={formData.licencia_medica} onChange={handleChange} required />
          </div>
          <div className="form-col">
            <label className="small">Fecha de Ingreso</label>
            <input type="date" name="fecha_ingreso" value={formData.fecha_ingreso} onChange={handleChange} required />
          </div>
          <div className="form-col" style={{ width: '100%', marginTop: '1rem' }}>
            <button className="primary" type="submit">{editingId ? 'Actualizar' : 'Registrar'} Doctor</button>
            {editingId && <button type="button" onClick={limpiar} style={{marginLeft: '10px'}}>Cancelar</button>}
          </div>
        </form>
      </div>
      <div className="card" style={{ marginTop: '20px' }}>
        <h3>Listado de Doctores</h3>
        <div className="grid">
          {doctores.map(d => (
            <div key={d.id} className="card list-item">
              <div>
                <div style={{ fontWeight: 600 }}>{d.persona.nombre}</div>
                <div className="meta"><b>Especialidad:</b> {d.especialidad} </div>
                <div className='meta'><b>Licencia Médica:</b> {d.licencia_medica}</div>
                <div className="small"><b>Ingreso</b> {d.fecha_ingreso}</div>
              </div>
              <div className="actions">
                <button onClick={() => editar(d)}>Editar</button>
                <button className="btn-danger" onClick={() => eliminar(d.id)}>Eliminar</button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}