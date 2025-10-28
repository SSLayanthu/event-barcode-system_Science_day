import React from 'react';
const params = new URLSearchParams(window.location.search);
const applicant = params.get('applicant');

export default function Confirm(){
  return (<div style={{padding:20}}>
    <h2>Registration Confirmed</h2>
    <p>Your Applicant ID: {applicant}</p>
    <p>Check your email for the barcode. Present it at check-in.</p>
  </div>);
}
