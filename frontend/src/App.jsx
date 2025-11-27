import React, {useEffect, useState} from 'react';
import axios from 'axios';

export default function App(){
  const [status, setStatus] = useState('loading');
  useEffect(()=>{
    axios.get('/api/v1/health')
      .then(r=> setStatus(r.data.status))
      .catch(()=> setStatus('error'));
  },[]);
  return (
    <div style={{padding:20,fontFamily:'Arial, sans-serif'}}>
      <h1>Health Guard</h1>
      <p>Backend status: <strong>{status}</strong></p>
      <p>Connect your wearable ingestion endpoints to <code>/api/v1/vitals</code></p>
    </div>
  );
}
