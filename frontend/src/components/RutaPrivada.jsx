import React from 'react';
import { Navigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const RutaPrivada = ({ children }) => {
  const { usuario, loading } = useAuth();

  if (loading) {
    return <p>Cargando...</p>;
  }

  if (!usuario) {
    return <Navigate to="/login" />;
  }

  return children;
};

export default RutaPrivada;