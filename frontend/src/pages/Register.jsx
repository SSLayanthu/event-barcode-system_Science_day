import React, {useState} from 'react';
import { registerApplicant } from '../api';

export default function Register(){
  const params = new URLSearchParams(window.location.search);
  const session = params.get('session') || 'SESSION_DEMO';
  const [name,setName]=useState(''); const [email,setEmail]=useState(''); const [q,setQ]=useState('');
  const [done,setDone]=useState(null);

  async function submit(e){
    e.preventDefault();
    const r = await registerApplicant({name,email,session_id:session,question:q});
    if(r && r.applicant_id) {
      window.location = `/?confirmed=1&applicant=${r.applicant_id}`;
    } else {
      alert('Registration failed');
    }
  }

  return (<div style={{padding:20}}>
    <h2>Register for session {session}</h2>
    <form onSubmit={submit}>
      <div><input placeholder='Name' value={name} onChange={e=>setName(e.target.value)} required/></div>
      <div><input placeholder='Email' value={email} onChange={e=>setEmail(e.target.value)} required/></div>
      <div><textarea placeholder='Question (optional)' value={q} onChange={e=>setQ(e.target.value)} /></div>
      <button type='submit'>Register</button>
    </form>
  </div>);
}
