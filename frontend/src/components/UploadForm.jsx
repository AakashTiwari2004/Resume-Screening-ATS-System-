import React, {useState} from 'react'

export default function UploadForm({onResults}){
  const [resumeFile, setResumeFile] = useState(null)
  const [jobTitle, setJobTitle] = useState('')
  const [jobDesc, setJobDesc] = useState('')

  const uploadResume = async () =>{
    if(!resumeFile) return alert('Select a file')
    const fd = new FormData()
    fd.append('file', resumeFile)
    const res = await fetch('/api/upload-resume', {method:'POST', body:fd})
    const j = await res.json()
    alert('Uploaded resume id: '+ j.id)
  }

  const uploadJob = async () =>{
    if(!jobTitle || !jobDesc) return alert('Provide job title and description')
    const fd = new FormData()
    fd.append('title', jobTitle)
    fd.append('description', jobDesc)
    const res = await fetch('/api/upload-job', {method:'POST', body:fd})
    const j = await res.json()
    alert('Uploaded job id: '+ j.id)
  }

  const rank = async () =>{
    if(!jobDesc) return alert('Provide job description to rank')
    const fd = new FormData()
    fd.append('job_text', jobDesc)
    fd.append('top_k', '10')
    const res = await fetch('/api/rank-candidates', {method:'POST', body:fd})
    const j = await res.json()
    onResults(j.results || [])
  }

  return (
    <div>
      <div>
        <label>Resume (PDF/DOCX): </label>
        <input type='file' onChange={e=>setResumeFile(e.target.files[0])} />
        <button onClick={uploadResume}>Upload Resume</button>
      </div>
      <div style={{marginTop:20}}>
        <label>Job Title:</label>
        <input value={jobTitle} onChange={e=>setJobTitle(e.target.value)} />
        <br />
        <label>Job Description:</label>
        <br />
        <textarea rows={6} cols={60} value={jobDesc} onChange={e=>setJobDesc(e.target.value)} />
        <br />
        <button onClick={uploadJob}>Upload Job</button>
        <button onClick={rank} style={{marginLeft:10}}>Rank Candidates</button>
      </div>
    </div>
  )
}
