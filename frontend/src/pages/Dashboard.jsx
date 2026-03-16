import React from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';



const Dashboard = () => {
  const { usuario, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  if (!usuario) {
    return <p>Cargando...</p>; // O redirigir a login
  }

  return (
    <div style={{ padding: '20px' }}>
      <header style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid #eee', paddingBottom: '10px' }}>
        <h1>Gestión Clínica</h1>
        <div>
            <span>Hola, <strong>{usuario.username}</strong> ({usuario.rol})</span>
            <button onClick={handleLogout} style={{ marginLeft: '15px', padding: '5px 10px', cursor: 'pointer' }}>Cerrar Sesión</button>
        </div>
      </header>
      
      <main style={{ marginTop: '20px' }}>
        <h3>Panel de Control</h3>
        <p>Bienvenido al área privada. Aquí podrás gestionar las citas, pacientes y doctores según tu rol.</p>
        
        {/* Ejemplo de contenido condicional basado en rol */}
        {usuario.rol === 'admin' && (
            <div style={{ backgroundColor: '#f8f9fa', padding: '15px', marginTop: '10px' }}>
                <h4>Opciones de Administrador</h4>
                <ul>
                    <li>Gestionar Usuarios</li>
                    <li>Configuración del Sistema</li>
                </ul>
            </div>
        )}
      </main>
    </div>
  );
};

export default Dashboard;