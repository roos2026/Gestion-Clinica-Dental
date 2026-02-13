import React, { useState, useEffect } from 'react'
import api from '../services/api'

export default function RegistroUsuario() {
  const [usuarios, setUsuarios] = useState([])
  const [editingId, setEditingId] = useState(null)
  const [formData, setFormData] = useState({
    username: '',
    password: '',
    rol: 'recepcionista'
  })

  useEffect(() => {
    cargarUsuarios()
  }, [])

  const cargarUsuarios = async () => {
    try {
      const { data } = await api.get('/usuarios/')
      setUsuarios(data)
    } catch (error) {
      console.error('Error al cargar usuarios:', error)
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
        await api.put(`/usuarios/${editingId}`, formData)
        alert('Usuario actualizado exitosamente')
      } else {
        await api.post('/usuarios/', formData)
        alert('Usuario creado exitosamente')
      }
      limpiar()
      cargarUsuarios()
    } catch (error) {
      console.error(error)
      alert('Error: ' + (error.response?.data?.detail || error.message))
    }
  }

  const limpiar = () => {
    setEditingId(null)
    setFormData({
      username: '',
      password: '',
      rol: 'recepcionista'
    })
  }

  const editar = (usuario) => {
    setEditingId(usuario.id)
    setFormData({
      username: usuario.username,
      password: usuario.password || '', 
      rol: usuario.rol
    })
  }

  const eliminar = async (id) => {
    if (!window.confirm('¿Está seguro de eliminar este usuario?')) return
    try {
      await api.delete(`/usuarios/${id}`)
      cargarUsuarios()
    } catch (error) {
      console.error(error)
      alert('Error al eliminar')
    }
  }

  return (
    <div className="container">
      <h2>Gestión de Usuarios</h2>
      <div className="card">
        <form className="grid" onSubmit={guardar}>
          <div className="form-col">
            <label className="small">Nombre de Usuario</label>
            <input name="username" value={formData.username} onChange={handleChange} required />
          </div>
          <div className="form-col">
            <label className="small">Contraseña</label>
            <input type="text" name="password" value={formData.password} onChange={handleChange} required placeholder="Contraseña" />
          </div>
          <div className="form-col">
            <label className="small">Rol</label>
            <select name="rol" value={formData.rol} onChange={handleChange} required>
              <option value="recepcionista">Recepcionista</option>
              <option value="doctor">Doctor</option>
              <option value="admin">Administrador</option>
            </select>
          </div>
          <div className="form-col" style={{ width: '100%', marginTop: '1rem' }}>
            <button className="primary" type="submit">{editingId ? 'Actualizar' : 'Crear'} Usuario</button>
            {editingId && <button type="button" onClick={limpiar} style={{ marginLeft: '10px' }}>Cancelar</button>}
          </div>
        </form>
      </div>

      <div className="card" style={{ marginTop: '20px' }}>
        <h3>Listado de Usuarios</h3>
        <div className="grid">
          {usuarios.map(u => (
            <div key={u.id} className="card list-item">
              <div>
                <div style={{ fontWeight: 600 }}>{u.username}</div>
                <div className="small"><b>Rol:</b> {u.rol}</div>
              </div>
              <div className="actions">
                <button onClick={() => editar(u)}>Editar</button>
                <button className="btn-danger" onClick={() => eliminar(u.id)}>Eliminar</button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}