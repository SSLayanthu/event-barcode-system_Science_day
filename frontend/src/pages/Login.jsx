import React, {useState} from 'react';
import { adminLogin } from '../api';

export default function Login({onLogin}) {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');

  async function submit(e) {
    e.preventDefault();
    const body = new URLSearchParams();
    body.append('username', username);
    body.append('password', password);

    const resp = await adminLogin(body.toString());
    if (resp.ok) {
      const data = await resp.json();
      const token = data.access_token;
      localStorage.setItem('admin_token', token);
      onLogin(token);
    } else {
      alert('Login failed');
    }
  }

  return (<div style={{padding:20}}>
    <h2>Admin Login</h2>
    <form onSubmit={submit}>
      <div><input placeholder='Username' value={username} onChange={e=>setUsername(e.target.value)} required/></div>
      <div><input placeholder='Password' type='password' value={password} onChange={e=>setPassword(e.target.value)} required/></div>
      <button type='submit'>Login</button>
    </form>
  </div>);
}
