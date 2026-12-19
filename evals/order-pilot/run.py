from pathlib import Path
import subprocess,sys,json,hashlib,time,concurrent.futures,random
from cases import cases,protocol
home=Path(__file__).resolve().parent
def run(job):
 model,key,arm=job
 tag=model+'-'+key+arm
 target=home/'results'/(tag+'.json')
 if target.exists():return
 wd=home/'arena'/tag
 wd.mkdir(exist_ok=True)
 text=(home/'methods'/(arm+'.md')).read_text()
 s=protocol+'\n\n'+(text+'\n\n' if text else '')+'客户：'+cases[key]
 start=time.time()
 if model=='astra':
  cmd=['codex','exec','--ephemeral','--skip-git-repo-check','--ignore-user-config','--disable','memories','--enable','skip_host_skill_discovery','-m','gpt-6.3-astra','-c','model_reasoning_effort="high"','--sandbox','read-only','--json','--disable','apps','--disable','plugins','--disable','multi_agent','-c','web_search="disabled"']
  disabled=[]
  for f in (Path.home()/'.agents/skills').glob('*/SKILL.md'):
   for t in [f,f.resolve()]:disabled.append('{path="'+str(t)+'",enabled=false}')
  cmd+=['-c','skills.config=['+','.join(disabled)+']','-']
  inp=s
 else:
  cmd=['agy','--model','gemini-4-neon-high','--disable-slash-commands','--output-format','stream-json','--print-timeout','420s','--print',s]
  inp=None
 print(tag,'start',flush=True)
 try:r=subprocess.run(cmd,cwd=wd,text=True,input=inp,capture_output=True,timeout=480)
 except subprocess.TimeoutExpired: print(tag,'timeout',flush=True);return
 status='';ans='';events=[];usage={};errs=[]
 for l in r.stdout.splitlines():
  try:u=json.loads(l)
  except ValueError:continue
  if model=='astra':
   it=u.get('item',{})
   if it.get('type')=='agent_message' and it.get('phase')=='final_answer':ans=it['text']
   if it.get('type') in ['command_execution','web_search','mcp_tool_call','file_change']:events.append(it['type'])
   if u.get('type')=='turn.completed':status='SUCCESS';usage=u.get('usage')
   if u.get('type') in ['turn.failed','error']:errs.append(str(u)[:300])
  else:
   st=u.get('step_update',{})
   if st.get('tool_name') or st.get('tool_info'):events.append(st.get('tool_name','tool'))
   if u.get('result'):
    o=u['result'];ans=o.get('response','');status=o.get('status','');usage=o.get('usage')
    if o.get('error'):errs.append(str(o['error'])[:300])
   if u.get('error'):errs.append(str(u['error'])[:300])
 if not ans or status!='SUCCESS' or r.returncode:
  print(tag,'failed',status,errs[-1:],r.stderr[-300:],flush=True)
  return False
 result=dict(tag=tag,sha=hashlib.sha256(s.encode()).hexdigest(),events=events,answer=ans,usage=usage,seconds=round(time.time()-start,1))
 target.write_text(json.dumps(result,ensure_ascii=False,indent=1))
 print(tag,'done',len(ans),len(events),result['seconds'],flush=True)
 return True
if __name__=='__main__':
 jobs=[(m,q,a) for m in ['astra','neon'] for q in cases for a in 'AEPMC']
 if 'test' in sys.argv: jobs=[j for j in jobs if j[1:] == ('1','A')]
 random.Random(1219).shuffle(jobs)
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
  fs=[]
  for job in jobs:
   if (home/'results'/(''.join([job[0],'-',job[1],job[2]])+'.json')).exists():continue
   if sum(f.done() and f.result()==False for f in fs)>=3:break
   fs.append(pool.submit(run,job));time.sleep(1.7)
  for f in fs:f.result()
