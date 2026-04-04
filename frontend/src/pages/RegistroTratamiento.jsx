import React, { useState, useEffect } from 'react'
import api from '../services/api'

export default function RegistroTratamiento() {
  const [tratamientos, setTratamientos] = useState([])
  const [editingId, setEditingId] = useState(null)
  const [formData, setFormData] = useState({
    nombre: '',
    duracion: '',
    costo: ''
  })

  useEffect(() => { loadData() }, [])

  const loadData = async () => {
    try {
      const response = await api.get('/tratamientos')
      setTratamientos(response.data)
    } catch (error) {
      console.error("Error cargando tratamientos:", error)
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
        await api.put(`/tratamientos/${editingId}`, formData)
        alert('Tratamiento actualizado exitosamente')
      } else {
        await api.post('/tratamientos', formData)
        alert('Tratamiento registrado exitosamente')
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
      nombre: '',
      duracion: '',
      costo: ''
    })
  }

  const editar = (tratamiento) => {
    setEditingId(tratamiento.id)
    setFormData({
      nombre: tratamiento.nombre,
      duracion: tratamiento.duracion,
      costo: tratamiento.costo
    })
  }

  const eliminar = async (id) => {
    if (!confirm('¿Está seguro de eliminar este tratamiento?')) return
    try {
      await api.delete(`/tratamientos/${id}`)
      loadData()
    } catch (error) {
      console.error(error)
      alert('Error al eliminar')
    }
  }

  return (
    <div className="container">
      <h2>Gestión de Tratamientos</h2>
      <div className="card">
        <form className="grid" onSubmit={guardar}>
          <div className="form-col">
            <label className="small">Nombre del Tratamiento</label>
            <input name="nombre" value={formData.nombre} onChange={handleChange} required />
          </div>
          <div className="form-col">
            <label className="small">Duración (ej. 30 min)</label>
            <input name="duracion" value={formData.duracion} onChange={handleChange} required />
          </div>
          <div className="form-col">
            <label className="small">Costo</label>
            <input type="number" step="0.01" name="costo" value={formData.costo} onChange={handleChange} required />
          </div>
          <div className="form-col" style={{ width: '100%', marginTop: '1rem' }}>
            <button className="primary" type="submit">{editingId ? 'Actualizar' : 'Registrar'} Tratamiento</button>
            {editingId && <button type="button" onClick={limpiar} style={{marginLeft: '10px'}}>Cancelar</button>}
          </div>
        </form>
      </div>

      <div className="card" style={{ marginTop: '20px' }}>
        <h3>Listado de Tratamientos</h3>
        <div className="grid">
          {tratamientos.map(t => (
            <div key={t.id} className="card list-item">
              <div>
                <div style={{ fontWeight: 600 }}>{t.nombre}</div>
                <div className="meta"><b>Duración:</b> {t.duracion} minutos</div>
                <div className="small"><b>Costo:</b> ${t.costo.toLocaleString('es-DO')}</div>
              </div>
              <div className="actions">
                <button onClick={() => editar(t)}>Editar</button>
                <button className="btn-danger" onClick={() => eliminar(t.id)}>Eliminar</button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}