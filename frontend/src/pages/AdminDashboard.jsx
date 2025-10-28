import React, {useState, useEffect} from 'react';
import { adminListSessions } from '../api';

export default function AdminDashboard(){
  const [sessions, setSessions] = useState([]);
  const token = localStorage.getItem('admin_token');

  useEffect(()=>{
    async function load(){
      const data = await adminListSessions(token);
      setSessions(data || []);
    }
    load();
  },[]);

  return (<div style={{padding:20}}>
    <h2>Admin Dashboard</h2>
    <div>
      <h3>Sessions</h3>
      <ul>{sessions.map(s=> <li key={s.session_id}>{s.title} - {s.session_id}</li>)}</ul>
    </div>
  </div>);
}
