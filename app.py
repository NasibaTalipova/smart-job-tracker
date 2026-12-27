"""Local job application tracker using FastAPI and SQLite."""
import os, sqlite3
from contextlib import closing
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
from typing import Literal
app=FastAPI(title="Smart Job Tracker")
def connect():
    db=sqlite3.connect(os.environ.get("TRACKER_DB","jobs.db")); db.row_factory=sqlite3.Row
    db.execute("CREATE TABLE IF NOT EXISTS jobs (id INTEGER PRIMARY KEY, company TEXT NOT NULL, role TEXT NOT NULL, status TEXT NOT NULL)")
    return db
class Job(BaseModel):
    company:str=Field(min_length=1,max_length=120)
    role:str=Field(min_length=1,max_length=120)
    status:Literal["saved","applied","interview","offer","closed"]="saved"
class Status(BaseModel):
    status:Literal["saved","applied","interview","offer","closed"]
@app.get("/jobs")
def jobs():
    with closing(connect()) as db: return [dict(r) for r in db.execute("SELECT * FROM jobs ORDER BY id DESC")]
@app.post("/jobs",status_code=201)
def create(job:Job):
    with closing(connect()) as db, db:
        cur=db.execute("INSERT INTO jobs(company,role,status) VALUES (?,?,?)",(job.company,job.role,job.status))
        return {"id":cur.lastrowid,**job.model_dump()}
@app.patch("/jobs/{job_id}")
def update(job_id:int,body:Status):
    with closing(connect()) as db, db:
        cur=db.execute("UPDATE jobs SET status=? WHERE id=?",(body.status,job_id))
        if cur.rowcount==0: raise HTTPException(404,"Job not found")
        return {"id":job_id,"status":body.status}
@app.get("/",response_class=HTMLResponse)
def ui():
    return """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Smart Job Tracker</title>
    <style>body{font:16px system-ui;background:#f4f6fb;color:#162236;max-width:900px;margin:40px auto;padding:20px}h1{font-size:38px}form,article{background:white;border:1px solid #dbe2ed;border-radius:12px;padding:18px;margin:12px 0}input,select,button{font:inherit;padding:10px;border:1px solid #cbd5e1;border-radius:7px}button{background:#164eaa;color:white;cursor:pointer}article{display:flex;justify-content:space-between;gap:12px;align-items:center}small{color:#506176}#message{color:#a32d20}</style>
    <h1>Smart Job Tracker</h1><p>Track applications from saved to offer.</p><form id="form"><input id="company" aria-label="Company" placeholder="Company" required maxlength="120"><input id="role" aria-label="Role" placeholder="Role" required maxlength="120"><button>Add application</button></form><p id="message" role="status"></p><section id="list"></section>
    <script>const form=document.querySelector('#form'),list=document.querySelector('#list'),msg=document.querySelector('#message');
    async function load(){const r=await fetch('/jobs');if(!r.ok)throw Error('Unable to load');list.replaceChildren();for(const j of await r.json()){const a=document.createElement('article'),t=document.createElement('div'),title=document.createElement('strong'),sub=document.createElement('small'),select=document.createElement('select');title.textContent=j.role;sub.textContent=' — '+j.company;t.append(title,sub);for(const status of ['saved','applied','interview','offer','closed']){const o=document.createElement('option');o.value=status;o.textContent=status;select.append(o)}select.value=j.status;select.setAttribute('aria-label','Application status');select.onchange=async()=>{const r=await fetch('/jobs/'+j.id,{method:'PATCH',headers:{'Content-Type':'application/json'},body:JSON.stringify({status:select.value})});if(!r.ok){msg.textContent='Could not save';await load()}};a.append(t,select);list.append(a)}}
    form.onsubmit=async e=>{e.preventDefault();const r=await fetch('/jobs',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({company:document.querySelector('#company').value,role:document.querySelector('#role').value})});if(r.ok){form.reset();msg.textContent='';await load()}else msg.textContent='Could not add application'};load().catch(e=>msg.textContent=e.message)</script></html>"""
