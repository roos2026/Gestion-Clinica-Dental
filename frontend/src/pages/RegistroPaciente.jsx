import React, { useState, useEffect } from 'react'
import api from '../services/api'

export default function RegistroPaciente() {
  const [personas, setPersonas] = useState([])
  const [pacientes, setPacientes] = useState([])
  const [editingId, setEditingId] = useState(null)
  const [formData, setFormData] = useState({
    persona_id: '',
    fecha_registro: new Date().toISOString().split('T')[0], // Fecha actual por defecto
    observaciones: ''
  })

  // Cargar la lista de personas al montar el componente
  useEffect(() => { loadData() }, [])

  const loadData = async () => {
    try {
      const [resPersonas, resPacientes] = await Promise.all([
        api.get('/personas'),
        api.get('/pacientes')
      ])
      setPersonas(resPersonas.data)
      setPacientes(resPacientes.data)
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
        await api.put(`/pacientes/${editingId}`, formData)
        alert('Paciente actualizado exitosamente')
      } else {
        await api.post('/pacientes', formData)
        alert('Paciente registrado exitosamente')
      }
      
      // Resetear formulario
      limpiar()
      loadData()
    } catch (error) {
      console.error(error)
      alert('Error al registrar: ' + (error.response?.data?.detail || error.message))
    }
  }

  const limpiar = () => {
    setEditingId(null)
    setFormData({
      persona_id: '',
      fecha_registro: new Date().toISOString().split('T')[0],
      observaciones: ''
    })
  }

  const editar = (paciente) => {
    setEditingId(paciente.id)
    setFormData({
      persona_id: paciente.persona.id,
      fecha_registro: paciente.fecha_registro,
      observaciones: paciente.observaciones || ''
    })
  }

  const eliminar = async (id) => {
    if (!confirm('¿Está seguro de eliminar este paciente?')) return
    try {
      await api.delete(`/pacientes/${id}`)
      loadData()
    } catch (error) {
      console.error(error)
      alert('Error al eliminar')
    }
  }

  return (
    <div className="container">
      <h2>Registro de Pacientes</h2>
      <div className="card">
        <form className="grid" onSubmit={guardar}>
          
          <div className="form-col">
            <label className="small">Seleccionar Persona</label>
            <select name="persona_id" value={formData.persona_id} onChange={handleChange} required>
              <option value="">-- Seleccione una persona --</option>
              {personas.map(persona => (
                <option key={persona.id} value={persona.id}>
                  {persona.nombre} - {persona.documento_numero}
                </option>
              ))}
            </select>
          </div>

          <div className="form-col">
            <label className="small">Fecha de Registro</label>
            <input type="date" name="fecha_registro" value={formData.fecha_registro} onChange={handleChange} required />
          </div>

          <div className="form-col">
            <label className="small">Observaciones</label>
            <textarea className="textarea" name="observaciones" value={formData.observaciones} onChange={handleChange} rows="4"></textarea>
          </div>

          <div className="form-col" style={{ width: '100%', marginTop: '1rem' }}>
            <button className="primary" type="submit">{editingId ? 'Actualizar' : 'Registrar'} Paciente</button>
            {editingId && <button type="button" onClick={limpiar} style={{marginLeft: '10px'}}>Cancelar</button>}
          </div>

        </form>
      </div>

      <div className="card" style={{ marginTop: '20px' }}>
        <h3>Listado de Pacientes</h3>
        <div className="grid">
          {pacientes.map(p => (
            <div key={p.id} className="card list-item">
              <div>
                <div style={{ fontWeight: 600 }}>{p.persona.nombre}</div>
                <div className="meta"> <b>Historial:</b>  {p.numero_historial_clinico} </div>
                  <div className='meta'><b>Fecha de Registro:</b> {p.fecha_registro}
                </div>
                <div className="meta"><b>Observacion:</b> {p.observaciones || 'Sin observaciones'} </div>
              </div>
              <div className="actions">
                <button onClick={() => editar(p)}>Editar</button>
                <button className="btn-danger" onClick={() => eliminar(p.id)}>Eliminar</button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}
