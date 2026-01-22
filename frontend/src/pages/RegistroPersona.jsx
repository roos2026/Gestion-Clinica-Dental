import React, { useState, useEffect } from 'react'
import api from '../services/api'

export default function RegistroPersona() {
  const [personas, setPersonas] = useState([])
  const [busqueda, setBusqueda] = useState('')
  const [editingId, setEditingId] = useState(null)
  const [formData, setFormData] = useState({
    nombre: '',
    fecha_nacimiento: '',
    genero: '',
    email: '',
    telefono: '',
    direccion: '',
    documento_tipo: '',
    documento_numero: ''
  })

  useEffect(() => {
    cargarPersonas()
  }, [])

  const cargarPersonas = async () => {
    try {
      const { data } = await api.get('/personas')
      setPersonas(data)
    } catch (error) {
      console.error('Error al cargar personas:', error)
    }
  }

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({ ...prev, [name]: value }))
  }

  async function guardar(e) {
    e.preventDefault()
    try {
      if (editingId) {
        await api.put(`/personas/${editingId}`, formData)
        alert('Persona actualizada exitosamente')
      } else {
        await api.post('/personas', formData)
        alert('Registro exitoso')
      }
      limpiar()
      cargarPersonas()
    } catch (error) {
      console.error(error)
      alert('Error al registrar: ' + (error.response?.data?.detail || error.message))
    }
  }

  const limpiar = () => {
    setEditingId(null)
    setFormData({
      nombre: '',
      fecha_nacimiento: '',
      genero: '',
      email: '',
      telefono: '',
      direccion: '',
      documento_tipo: '',
      documento_numero: ''
    })
  }

  const editar = (p) => {
    setEditingId(p.id)
    setFormData({
      nombre: p.nombre,
      fecha_nacimiento: p.fecha_nacimiento,
      genero: p.genero,
      email: p.email,
      telefono: p.telefono,
      direccion: p.direccion,
      documento_tipo: p.documento_tipo,
      documento_numero: p.documento_numero
    })
  }

  const eliminar = async (id) => {
    if (!window.confirm('¿Está seguro de eliminar esta persona?')) return
    try {
      await api.delete(`/personas/${id}`)
      cargarPersonas()
    } catch (error) {
      console.error(error)
      alert('Error al eliminar')
    }
  }

  // Filtrar personas por nombre o documento
  const personasFiltradas = !busqueda 
    ? [] 
    : personas.filter(p => 
        p.nombre.toLowerCase().includes(busqueda.toLowerCase()) ||
        p.documento_numero.includes(busqueda)
      )

  return (
    <div className="container">
      <h2>Registro</h2>
      <div className="card">
        <form className="grid" onSubmit={guardar}>
          
          <div className="form-col">
            <label className="small">Nombre Completo</label>
            <input 
              name="nombre" 
              placeholder="Nombre Completo" 
              value={formData.nombre} 
              onChange={handleChange} 
              required 
            />
          </div>

          <div className="form-col">
            <label className="small">Fecha de Nacimiento</label>
            <input 
              type="date" 
              name="fecha_nacimiento" 
              value={formData.fecha_nacimiento} 
              onChange={handleChange} 
              required 
            />
          </div>

          <div className="form-col">
            <label className="small">Género</label>
            <select name="genero" value={formData.genero} onChange={handleChange} required>
              <option value="">Seleccione</option>
              <option value="Masculino">Masculino</option>
              <option value="Femenino">Femenino</option>
            </select>
          </div>

          <div className="form-col">
            <label className="small">Email</label>
            <input 
              type="email" 
              name="email" 
              placeholder="correo@ejemplo.com" 
              value={formData.email} 
              onChange={handleChange} 
              required 
            />
          </div>

          <div className="form-col">
            <label className="small">Teléfono</label>
            <input 
              name="telefono" 
              placeholder="Teléfono" 
              value={formData.telefono} 
              onChange={handleChange} 
              required 
            />
          </div>

          <div className="form-col">
            <label className="small">Dirección</label>
            <input 
              name="direccion" 
              placeholder="Dirección" 
              value={formData.direccion} 
              onChange={handleChange} 
              required 
            />
          </div>

          <div className="form-col">
            <label className="small">Tipo de Documento</label>
            <select name="documento_tipo" value={formData.documento_tipo} onChange={handleChange} required>
              <option value="">Seleccione</option>
              <option value="DNI">DNI</option>
              <option value="PASAPORTE">Pasaporte</option>
              <option value="CEDULA">Cédula</option>
            </select>
          </div>

          <div className="form-col">
            <label className="small">Número de Documento</label>
            <input 
              name="documento_numero" 
              placeholder="Número de Documento" 
              value={formData.documento_numero} 
              onChange={handleChange} 
              required 
            />
          </div>

          <div className="form-col" style={{ width: '100%', marginTop: '1rem' }}>
            <button className="primary" type="submit">{editingId ? 'Actualizar' : 'Registrar'}</button>
            {editingId && <button type="button" onClick={limpiar} style={{ marginLeft: '10px' }}>Cancelar</button>}
          </div>

        </form>
      </div>

      <div className="card" style={{ marginTop: '20px' }}>
        <h3>Listado de Personas</h3>
        
        <div className="form-col" style={{ marginBottom: '15px' }}>
          <input 
            type="text" 
            placeholder="Buscar por nombre o documento..." 
            value={busqueda}
            onChange={(e) => setBusqueda(e.target.value)}
            style={{ width: '100%', padding: '8px' }}
          />
        </div>

        <div className="grid">
          {personasFiltradas.map(p => (
            <div key={p.id} className="card list-item">
              <div>
                <div style={{ fontWeight: 600 }}>{p.nombre}</div>
                <div className="small"><b>Fecha de nacimeiento:</b> {p.fecha_nacimiento}</div>
                <div className="small"><b>Genero:</b> {p.genero}</div>
                <div className="small"><b>{p.documento_tipo}:</b> {p.documento_numero}</div>
                <div className="small"><b>Direcion:</b> {p.direccion}</div>
                <div className="small"><b>Correo:</b> {p.email} </div>
                <div className="small"> <b>Numero telefonico:</b> {p.telefono}</div>
              </div>
              <div className="actions">
                <button onClick={() => editar(p)}>Editar</button>
                <button className="btn-danger" onClick={() => eliminar(p.id)}>Eliminar</button>
              </div>
            </div>
          ))}
          {busqueda && personasFiltradas.length === 0 && <p>No se encontraron personas.</p>}
        </div>
      </div>
    </div>
  )
}