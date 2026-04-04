import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const Login = () => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const { login } = useAuth();
  const navigate = useNavigate();

  const handleUsernameChange = (e) => setUsername(e.target.value);
  const handlePasswordChange = (e) => setPassword(e.target.value);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    const resultado = await login(username, password);
    if (resultado.success) {
      navigate('/dashboard');
    } else {
      setError(resultado.message);
    }
  };

  return (
    // 🔵 FONDO: color azul oscuro corporativo
    <div style={{
      minHeight: '100vh',
      background: '#1a2744',
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'center',
      padding: '1rem'
    }}>

      {/* 🟦 TARJETA del formulario */}
      <div style={{
        background: 'white',
        borderRadius: '16px',
        padding: '2.5rem 2rem',
        width: '100%',
        maxWidth: '400px',
        boxShadow: '0 8px 32px rgba(0,0,0,0.18)'
      }}>

        {/* 🔒 LOGO / ícono superior */}
        <div style={{ textAlign: 'center', marginBottom: '2rem' }}>
          <div style={{
            width: '52px', height: '52px',
            borderRadius: '12px',
            background: '#1a2744',
            display: 'flex', alignItems: 'center', justifyContent: 'center',
            margin: '0 auto 1rem'
          }}>
            🔒
          </div>
          <h2 style={{ margin: 0, fontSize: '20px', fontWeight: '600', color: '#1a2744' }}>
            Ingreso al Sistema
          </h2>
          <p style={{ margin: '4px 0 0', fontSize: '13px', color: '#6b7280' }}>
            Ingresa tus credenciales para continuar
          </p>
        </div>

        <form onSubmit={handleSubmit}>
          {/* INPUT Usuario */}
          <div style={{ marginBottom: '1rem' }}>
            <label style={{ display: 'block', fontSize: '13px', fontWeight: '500', color: '#374151', marginBottom: '6px' }}>
              Usuario
            </label>
            <input
              type="text"
              value={username}
              onChange={handleUsernameChange}
              placeholder="Tu nombre de usuario"
              required
              style={{
                width: '100%',
                boxSizing: 'border-box',
                padding: '10px 12px',
                fontSize: '14px',
                borderRadius: '8px',
                border: '1px solid #d1d5db',
                background: '#f9fafb',
                outline: 'none'
              }}
            />
          </div>

          {/* INPUT Contraseña */}
          <div style={{ marginBottom: '1.5rem' }}>
            <label style={{ display: 'block', fontSize: '13px', fontWeight: '500', color: '#374151', marginBottom: '6px' }}>
              Contraseña
            </label>
            <input
              type="password"
              value={password}
              onChange={handlePasswordChange}
              placeholder="••••••••"
              required
              style={{
                width: '100%',
                boxSizing: 'border-box',
                padding: '10px 12px',
                fontSize: '14px',
                borderRadius: '8px',
                border: '1px solid #d1d5db',
                background: '#f9fafb',
                outline: 'none'
              }}
            />
          </div>

          {/* ERROR */}
          {error && (
            <div style={{
              background: '#fef2f2',
              border: '1px solid #fca5a5',
              borderRadius: '8px',
              padding: '10px 12px',
              marginBottom: '1rem',
              fontSize: '13px',
              color: '#dc2626'
            }}>
              {error}
            </div>
          )}

          {/* BOTÓN */}
          <button
            type="submit"
            style={{
              width: '100%',
              padding: '11px',
              background: '#1a2744',
              color: 'white',
              border: 'none',
              borderRadius: '8px',
              fontSize: '14px',
              fontWeight: '600',
              cursor: 'pointer',
              letterSpacing: '0.3px'
            }}
          >
            Iniciar sesión
          </button>
        </form>

        <p style={{ textAlign: 'center', fontSize: '12px', color: '#9ca3af', margin: '1.25rem 0 0' }}>
          Sistema de acceso restringido
        </p>
      </div>
    </div>
  );
};

export default Login;