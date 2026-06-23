import React from 'react'

export default function Results({items}){
  if(!items || items.length===0) return <div>No results</div>
  return (
    <table border="1" cellPadding={6} style={{borderCollapse:'collapse'}}>
      <thead>
        <tr><th>Rank</th><th>Candidate ID</th><th>Score</th><th>Filename</th></tr>
      </thead>
      <tbody>
        {items.map((it, idx)=> (
          <tr key={it.id}>
            <td>{idx+1}</td>
            <td>{it.id}</td>
            <td>{(it.score||0).toFixed(4)}</td>
            <td>{it.metadata && it.metadata.filename}</td>
          </tr>
        ))}
      </tbody>
    </table>
  )
}
