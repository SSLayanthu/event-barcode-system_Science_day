import React, {useEffect, useRef, useState} from 'react';
import { verifyBarcode } from '../api';
import { Html5Qrcode } from 'html5-qrcode';

export default function ScanDesk(){
  const [msg,setMsg]=useState('Ready to scan');
  const qrcodeRegionId = 'html5qr-region';

  useEffect(()=>{
    const html5QrCode = new Html5Qrcode(qrcodeRegionId);
    html5QrCode.start({ facingMode: 'environment' }, { fps: 10, qrbox: 250 },
      async (decodedText, decodedResult) => {
        const res = await verifyBarcode(decodedText);
        if(res && res.status==='ok') setMsg(`Checked in: ${res.name}`);
        else setMsg('Not found');
        html5QrCode.stop();
      },
      (errorMessage) => {
      }).catch(err=>{console.error(err); setMsg('Scanner init failed')});
    return ()=>{ Html5Qrcode.getCameras().then(()=>{}).catch(()=>{}); };
  },[]);

  return (<div style={{padding:20}}>
    <h2>Attendance Scanner</h2>
    <div id={qrcodeRegionId} style={{width:300}}></div>
    <p>{msg}</p>
  </div>);
}
