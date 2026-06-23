import React, {useState} from 'react'
import UploadForm from './components/UploadForm'
import Results from './components/Results'

export default function App(){
  const [results, setResults] = useState([])
  return (
    <div style={{padding:20,fontFamily:'Arial'}}>
      <h2>ATS System - Upload</h2>
      <UploadForm onResults={setResults} />
      <hr />
      <h3>Results</h3>
      <Results items={results} />
    </div>
  )
}
