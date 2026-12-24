import { useState } from "react";
const API=import.meta.env.VITE_API_URL||"http://localhost:8000";
const sample="I support expanding access to public libraries because they improve learning opportunities for everyone. For example, research shows that community learning spaces can help students access resources. Therefore, local governments should invest in inclusive library services.";
export default function App(){
 const [text,setText]=useState(sample),[result,setResult]=useState(null),[error,setError]=useState(""),[busy,setBusy]=useState(false);
 async function analyze(e){e.preventDefault();setBusy(true);setError("");setResult(null);
  try{const r=await fetch(`${API}/analyze`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({text})});const data=await r.json();if(!r.ok)throw new Error(data.detail||"Analysis failed");setResult(data);}
  catch(err){setError(err.message+" — Check that the API is running.");}finally{setBusy(false);}}
 return <div className="app"><header><a className="brand" href="#">◉ Debate<span>Pulse</span><sup> AI</sup></a><span className="top-note">ARGUMENT ANALYSIS STUDIO</span></header>
 <main><section className="hero"><p className="eyebrow">LISTEN CLOSER. THINK CLEARER.</p><h1>Every argument has<br/><span>a pulse.</span></h1><p>Explore language patterns, stance cues, and argument signals in debate statements.</p></section>
 <div className="workspace"><form className="input-panel" onSubmit={analyze}><div className="panel-title"><div><small>01 — YOUR INPUT</small><h2>Debate statement</h2></div><span className="counter">{text.trim().split(/\s+/).filter(Boolean).length} words</span></div>
 <textarea value={text} onChange={e=>setText(e.target.value)} maxLength={10000} placeholder="Paste a debate statement or argument here..." />
 <div className="form-bottom"><button type="button" className="sample" onClick={()=>setText(sample)}>Load sample</button><button className="analyze" disabled={busy||text.trim().length<20}>{busy?"Analysing...":"Analyse statement ↗"}</button></div>
 {error&&<p className="error">{error}</p>}</form>
 <section className="results"><div className="panel-title"><div><small>02 — ANALYSIS</small><h2>Pulse report</h2></div><span className="live">● BASELINE</span></div>
 {!result?<div className="empty"><div className="pulse">〰</div><h3>Waiting for your argument</h3><p>Your analysis will appear here after you submit a statement.</p></div>:
 <><div className="metrics"><div className="metric"><small>SENTIMENT CUES</small><strong>{result.sentiment}</strong></div><div className="metric"><small>STANCE SIGNAL</small><strong>{result.stance}</strong></div><div className="metric"><small>WORD COUNT</small><strong>{result.word_count}</strong></div></div>
 <h3 className="subhead">Argument signals</h3><div className="signal-grid"><div><span>Reasoning cues</span><b>{result.argument_cues}</b></div><div><span>Evidence cues</span><b>{result.evidence_cues}</b></div><div><span>Positive words</span><b>{result.positive_cues}</b></div><div><span>Negative words</span><b>{result.negative_cues}</b></div></div>
 <h3 className="subhead">Frequent terms</h3><div className="terms">{result.frequent_terms.map(x=><span key={x.term}>{x.term}<b>{x.count}</b></span>)}</div>
 <p className="disclaimer">{result.limitations}</p></>}
 </section></div><footer>DebatePulse AI · Exploratory NLP baseline · Analysis is not a judgment of truth or argument quality.</footer></main></div>;
}
