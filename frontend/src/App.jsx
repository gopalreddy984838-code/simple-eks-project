import {useEffect,useState} from "react";
export default function App(){
 const [items,setItems]=useState([]),[name,setName]=useState(""),[error,setError]=useState("");
 async function load(){try{const r=await fetch("/api/items");if(!r.ok)throw Error("API returned "+r.status);setItems(await r.json());setError("")}catch(e){setError(e.message)}}
 useEffect(()=>{load()},[]);
 async function add(e){e.preventDefault();if(!name.trim())return;try{const r=await fetch("/api/items",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({name})});if(!r.ok)throw Error("Could not save item");setName("");load()}catch(e){setError(e.message)}}
 return <main><small>AWS EKS LEARNING PROJECT</small><h1>Simple Item Tracker</h1><p>React · FastAPI · PostgreSQL</p><form onSubmit={add}><input value={name} onChange={e=>setName(e.target.value)} placeholder="e.g. Learn Kubernetes"/><button>Add item</button></form>{error&&<p className="error">{error}</p>}<h2>Your items</h2>{items.length===0?<p>No items yet. Add your first one.</p>:<ul>{items.map(x=><li key={x.id}>{x.name}<span>#{x.id}</span></li>)}</ul>}<button className="refresh" onClick={load}>Refresh</button><footer>Learn containers, Kubernetes, Terraform and CI/CD.</footer></main>
}
