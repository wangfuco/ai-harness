from pathlib import Path
import json,hashlib,random,sys
from cases import cases,protocol
root=Path(__file__).resolve().parent
def get(arm):return (root/'methods'/(arm+'.md')).read_text()
e=get('E').split('\n\n')
i=next(i for i,x in enumerate(e) if x.startswith('When a user-controlled source, definition'))
assert get('M').split('\n\n')==e[:i]+e[i+1:]
assert get('P').split('\n\n')==e[:i]+[e[i+1],e[i]]+e[i+2:]
keys={}
for q in cases:
 labels=[m+'-'+q+a for m in ['astra','neon'] for a in 'AEPMC']
 random.Random('order-test1'+q).shuffle(labels)
 keys.update({q+chr(97+i):tag for i,tag in enumerate(labels)})
def read(tag):
 method=get(tag[-1])
 prompt=protocol+'\n\n'+(method+'\n\n' if method else '')+'客户：'+cases[tag[-2]]
 t=root/'results'/(tag+'.json')
 if not t.exists():return
 r=json.loads(t.read_text())
 assert hashlib.sha256(prompt.encode()).hexdigest()==r['sha'] and r['tag']==tag
 if r['events']: print(tag,'EXCLUDED',r['events'][:3]);return
 return r
if __name__=='__main__':
 for k,tag in keys.items():
  r=read(tag)
  if r is None:continue
  if not sys.argv[1:]: print(k,len(r['answer']),end=' | ')
  elif k in sys.argv[1:] or k[0] in sys.argv[1:]:print('\n'+k+' '+r['answer'].strip())
