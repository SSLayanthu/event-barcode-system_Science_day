import React from 'react';
import Register from './pages/Register';
import Confirm from './pages/Confirm';
import ScanDesk from './pages/ScanDesk';
import Feedback from './pages/Feedback';
import Login from './pages/Login';
import AdminDashboard from './pages/AdminDashboard';

const params = new URLSearchParams(window.location.search);
const path = window.location.pathname;
const token = localStorage.getItem('admin_token');

export default function App(){
  if(path.startsWith('/admin')) {
    if(!token) return <Login onLogin={() => window.location.reload()} />;
    return <AdminDashboard />;
  }
  if(path.startsWith('/scan')) return <ScanDesk />;
  if(path.startsWith('/feedback')) return <Feedback />;
  if(params.get('confirmed')) return <Confirm />;
  return <Register />;
}
