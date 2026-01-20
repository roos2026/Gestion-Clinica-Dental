import React, { useState } from 'react'
import api from '../services/api'

export default function RegistroPersona() {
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

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({ ...prev, [name]: value }))
  }

  async function guardar(e) {
    e.preventDefault()
    try {
      await api.post('/personas/registro', formData)
      alert('Registro exitoso')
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
    } catch (error) {
      console.error(error)
      alert('Error al registrar: ' + (error.response?.data?.detail || error.message))
    }
  }

  return (
    <div className="container">
      <h2>Registro de Personas</h2>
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
              <option value="Otro">Otro</option>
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
            <button className="primary" type="submit">Registrar</button>
          </div>

        </form>
      </div>
    </div>
  )
}