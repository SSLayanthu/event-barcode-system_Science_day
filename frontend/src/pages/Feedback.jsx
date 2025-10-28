import React, {useState} from 'react';
import { submitFeedback } from '../api';

export default function Feedback(){
  const params = new URLSearchParams(window.location.search);
  const session = params.get('session') || 'SESSION_DEMO';
  const [applicant,setApplicant]=useState(''); const [rating,setRating]=useState(5); const [comments,setComments]=useState('');
  async function send(e){ e.preventDefault();
    const r = await submitFeedback(applicant, rating, comments);
    if(r && r.status==='ok') alert('Thanks for feedback');
    else alert('Error');
  }
  return (<div style={{padding:20}}>
    <h2>Feedback for {session}</h2>
    <form onSubmit={send}>
      <div><input placeholder='Applicant ID' value={applicant} onChange={e=>setApplicant(e.target.value)} required/></div>
      <div><input type='number' min='1' max='5' value={rating} onChange={e=>setRating(e.target.value)} /></div>
      <div><textarea placeholder='Comments' value={comments} onChange={e=>setComments(e.target.value)} /></div>
      <button type='submit'>Send Feedback</button>
    </form>
  </div>);
}
