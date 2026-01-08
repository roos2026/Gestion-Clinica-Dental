import React from 'react'
import { Routes, Route } from 'react-router-dom'
import Nav from './components/Nav'
import Pacientes from './pages/Pacientes'
import Empleados from './pages/Empleados'
import Citas from './pages/Citas'
import Tratamientos from './pages/Tratamientos'
import HistorialClinico from './pages/HistorialClinico'


export default function App() {
  return (
    <>
      <Nav />
      <main>
        <Routes>
          <Route path="/" element={<Pacientes />} />
          <Route path="/pacientes" element={<Pacientes />} />
          <Route path="/empleados" element={<Empleados />} />
          <Route path="/citas" element={<Citas />} />
          <Route path="/tratamientos" element={<Tratamientos />} />
          <Route path="/historial-clinico" element={<HistorialClinico />} />
        </Routes>
      </main>
    </>
  )
}
