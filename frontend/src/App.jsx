import { useEffect, useState } from 'react'

const modules = [
  ['food', '01', 'Food recognition', 'Identify meals and estimate visible nutrition.', '◎'],
  ['freshness', '02', 'Freshness screening', 'Look for visible signs that deserve attention.', '✳'],
  ['hygiene', '03', 'Kitchen hygiene', 'Review sampled frames from a kitchen video.', '▤'],
  ['recipe', '04', 'Smart cooking', 'Turn available ingredients into a recipe.', '⌁'],
  ['nutrition', '05', 'Nutrition planner', 'Build a general meal plan around your preferences.', '♡'],
]
const API = '/api'

function Result({ data, error }) {
  if (error) return <div className="result error">{error}</div>
  if (!data) return null
  return <div className="result"><div className="result-top"><span>ANALYSIS OUTPUT</span><b>{data.mode}</b></div>
    <pre>{data.result}</pre>
    {data.frames_reviewed && <small>{data.frames_reviewed} frames sampled</small>}
  </div>
}

function UploadModule({ type }) {
  const isVideo = type === 'hygiene'
  const [file, setFile] = useState(null), [data, setData] = useState(null), [error, setError] = useState(''), [busy, setBusy] = useState(false)
  const endpoint = type === 'food' ? 'food/analyze' : `${type}/analyze`
  async function submit(e) {
    e.preventDefault()
    if (!file) return
    setBusy(true); setError(''); setData(null)
    const body = new FormData(); body.append('file', file)
    try {
      const res = await fetch(`${API}/${endpoint}`, { method: 'POST', body })
      const json = await res.json()
      if (!res.ok) throw new Error(json.detail || 'Request failed')
      setData(json)
    } catch (err) { setError(err.message || 'Could not connect to the API. Is the backend running?') }
    finally { setBusy(false) }
  }
  return <form className="module-form" onSubmit={submit}>
    <label className="dropzone">
      <input type="file" accept={isVideo ? 'video/mp4,video/webm,video/quicktime' : 'image/png,image/jpeg,image/webp'} onChange={e => {setFile(e.target.files[0]);setData(null);setError('')}} />
      <span className="upload-icon">{isVideo ? '▧' : '＋'}</span>
      <strong>{file ? file.name : `Choose ${isVideo ? 'a video' : 'an image'}`}</strong>
      <small>{isVideo ? 'MP4 / WebM / MOV · up to 12 MB' : 'JPG / PNG / WebP · up to 12 MB'}</small>
    </label>
    <button className="primary" disabled={!file || busy}>{busy ? 'Analysing…' : 'Run analysis'} <span>↗</span></button>
    <Result data={data} error={error} />
  </form>
}

function TextModule({ type }) {
  const recipe = type === 'recipe'
  const [form, setForm] = useState(recipe ?
    {ingredients:'Tomato, onion, rice, peas', cuisine:'Indian', dietary_preferences:'None', time_minutes:30, servings:2} :
    {age:21, goal:'Balanced eating', activity:'Moderate', dietary_preferences:'No restriction', allergies:'None', meals_per_day:3})
  const [data,setData] = useState(null), [error,setError] = useState(''), [busy,setBusy] = useState(false)
  const fields = recipe ? [
    ['ingredients','Available ingredients','textarea'],['cuisine','Cuisine','text'],['dietary_preferences','Dietary preferences','text'],['time_minutes','Time available (minutes)','number'],['servings','Servings','number']
  ] : [
    ['age','Age','number'],['goal','Goal','text'],['activity','Activity level','text'],['dietary_preferences','Dietary preferences','text'],['allergies','Allergies to avoid','text'],['meals_per_day','Meals per day','number']
  ]
  function change(k,v){setForm(old=>({...old,[k]:['age','time_minutes','servings','meals_per_day'].includes(k)?Number(v):v}))}
  async function submit(e){
    e.preventDefault();setBusy(true);setError('');setData(null)
    try{
      const res=await fetch(`${API}/${recipe?'recipes/generate':'nutrition/plan'}`,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(form)})
      const json=await res.json();if(!res.ok)throw new Error(json.detail||'Request failed');setData(json)
    }catch(err){setError(err.message||'Could not connect to the API.')}
    finally{setBusy(false)}
  }
  return <form className="module-form text-form" onSubmit={submit}>
    <div className="fields">{fields.map(([key,label,kind])=><label className={kind==='textarea'?'wide':''} key={key}><span>{label}</span>{kind==='textarea'?<textarea required value={form[key]} onChange={e=>change(key,e.target.value)}/>:<input required type={kind} min={kind==='number'?1:undefined} value={form[key]} onChange={e=>change(key,e.target.value)}/>}</label>)}</div>
    <button className="primary" disabled={busy}>{busy?'Generating…':recipe?'Generate recipe':'Create meal plan'} <span>↗</span></button>
    <Result data={data} error={error}/>
  </form>
}

export default function App(){
  const [active,setActive]=useState('food'),[health,setHealth]=useState(null)
  useEffect(()=>{fetch(`${API}/health`).then(r=>r.json()).then(setHealth).catch(()=>setHealth({status:'offline',ai_enabled:false}))},[])
  const current=modules.find(m=>m[0]===active)
  return <div className="app-shell">
    <aside className="sidebar">
      <div className="brand"><div className="brand-mark">fv</div><div><b>food verse</b><small>INTELLIGENCE PLATFORM</small></div></div>
      <div className="side-label">WORKSPACE</div>
      <nav>{modules.map(([id,num,name,desc,icon])=><button key={id} className={active===id?'nav-item active':'nav-item'} onClick={()=>setActive(id)}><span className="nav-icon">{icon}</span><span>{name}</span><small>{num}</small></button>)}</nav>
      <div className="sidebar-bottom"><div className="status-dot"/><span>API {health?.status==='ok'?'CONNECTED':'NOT CONNECTED'}</span><small>{health?.ai_enabled?'AI ENABLED':'DEMO MODE'}</small></div>
    </aside>
    <main className="main">
      <header><span>FOOD INTELLIGENCE / WORKSPACE</span><div className="profile">FV <b>Food Verse AI</b></div></header>
      <section className="hero"><div className="eyebrow"><span/> MULTIMODAL FOOD INTELLIGENCE</div><h1>Understand your food.<br/><em>Make better choices.</em></h1><p>One intelligent space for food recognition, freshness insights, kitchen hygiene, cooking and nutrition.</p>
        <div className="hero-orbit"><div className="orbit o1"/><div className="orbit o2"/><div className="orbit-core">fv</div><span className="orbit-tag tag1">VISION</span><span className="orbit-tag tag2">NUTRITION</span><span className="orbit-tag tag3">AI</span></div>
      </section>
      <section className="workspace">
        <div className="module-heading"><div><div className="eyebrow">MODULE {current[1]} / 05</div><h2>{current[2]}</h2><p>{current[3]}</p></div><div className="module-symbol">{current[4]}</div></div>
        {active==='recipe'||active==='nutrition'?<TextModule key={active} type={active}/>:<UploadModule key={active} type={active}/>}
        <div className="notice"><b>Responsible use</b><span>AI outputs are estimates, not medical advice, food-safety certification or regulatory inspection. Always verify important decisions independently.</span></div>
      </section>
      <footer><span>FOOD VERSE AI · PROJECT PROTOTYPE</span><span>BUILT FOR RESPONSIBLE FOOD INTELLIGENCE</span></footer>
    </main>
  </div>
}
