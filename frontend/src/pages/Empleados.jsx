import React, { useEffect, useState } from 'react'
import api from '../services/api'

export default function Empleados(){
  const [items, setItems] = useState([])
  const [nombre, setNombre] = useState('')
  const [rol, setRol] = useState('')
  const [salario, setSalario] = useState('')
  const [telefono, setTelefono] = useState('')
  const [id, setId] = useState('')

  useEffect(()=>{ load() }, [])
  async function load(){
    const res = await api.get('/empleados/')
    setItems(res.data || [])
  }

  async function guardar(e){
    e.preventDefault()
    try {
      const payload = { nombre, rol, salario: Number(salario), telefono }
      if (id) {
        await api.put(`/empleados/${id}`, payload)
      } else {
        await api.post('/empleados/', payload)
      }
      limpiar()
      load()
    } catch (error) {
      console.error(error)
      alert('Error al guardar empleado')
    }
  }

  function editar(item) {
    setId(item.id)
    setNombre(item.nombre)
    setRol(item.rol)
    setSalario(item.salario)
    setTelefono(item.telefono)
  }

  function limpiar() {
    setId('')
    setNombre('')
    setRol('')
    setSalario('')
    setTelefono('')
  }

  async function eliminar(id){
    if(!confirm('Eliminar empleado?')) return
    try {
      await api.delete(`/empleados/${id}`)
      load()
    } catch (e) {
      console.error(e)
      alert('Error al eliminar')
    }
  }
  return (
    <div className="container">
      <h2>Empleados</h2>
      <div className="card">
        <form className="row" onSubmit={guardar}>
          <div className="form-col field-inline">
            <label className="small">Nombre</label>
            <input placeholder="Nombre" value={nombre} onChange={e=>setNombre(e.target.value)} />
          </div>
          <div className="form-col field-inline">
            <label className="small">Rol</label>
            <input placeholder="Rol" value={rol} onChange={e=>setRol(e.target.value)} />
          </div>
          <div className="form-col field-inline">
            <label className="small">Salario</label>
            <input placeholder="Salario" value={salario} onChange={e=>setSalario(e.target.value)} />
          </div>
          <div className="form-col field-inline">
            <label className="small">Teléfono</label>
            <input placeholder="Teléfono" value={telefono} onChange={e=>setTelefono(e.target.value)} />
          </div>
          <div className="form-col" style={{alignSelf:'end'}}>
            <button className="primary">{id ? 'Actualizar' : 'Crear'}</button>
            {id && <button type="button" onClick={limpiar} style={{marginLeft: 10}}>Cancelar</button>}
          </div>
        </form>
      </div>

      <div className="grid" style={{marginTop:12}}>
        {items.map(i=> (
          <div key={i.id} className="card list-item">
            <div>
              <div style={{fontWeight:600}}>Nombre: {i.nombre}</div>
              <div className="meta">Rol: {i.rol} • Salario: ${i.salario} • Teléfono: {i.telefono}</div>
            </div>
            <div className="actions">
              <button onClick={()=>editar(i)}>Editar</button>
              <button className="btn-danger" onClick={()=>eliminar(i.id)}>Eliminar</button>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
