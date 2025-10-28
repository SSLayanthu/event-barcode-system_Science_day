const API = process.env.REACT_APP_BACKEND_URL || 'http://localhost:8000';
export async function registerApplicant(data){
  const resp = await fetch(`${API}/register`, {
    method: 'POST',
    headers: {'Content-Type':'application/json'},
    body: JSON.stringify(data)
  });
  return resp.json();
}
export async function verifyBarcode(applicant_id){
  const resp = await fetch(`${API}/verify-barcode/${applicant_id}`, {method:'POST'});
  return resp.json();
}
export async function submitFeedback(applicant_id, rating, comments){
  const resp = await fetch(`${API}/submit-feedback/${applicant_id}?rating=${rating}&comments=${encodeURIComponent(comments)}`, {method:'POST'});
  return resp.json();
}
export async function adminLogin(formBody) {
  const resp = await fetch(`${API}/auth/login`, {
    method: 'POST',
    headers: {'Content-Type':'application/x-www-form-urlencoded'},
    body: formBody
  });
  return resp;
}
export async function adminListSessions(token){
  const resp = await fetch(`${API}/admin/list-sessions`, { headers: { 'Authorization': `Bearer ${token}` } });
  return resp.json();
}
