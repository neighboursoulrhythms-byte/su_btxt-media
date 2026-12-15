# extrae del transcript el stdout TSV de llamadas firecrawl bash que contengan un marcador
import json,sys
marker=sys.argv[1]; out=sys.argv[2]
J='/root/.claude/projects/-home-claude/69b14a64-3270-5b79-bb93-698aab847357.jsonl'
found=None
for line in open(J):
    if marker not in line: continue
    try: d=json.loads(line)
    except: continue
    msg=d.get('message',{})
    for c in (msg.get('content') or []) if isinstance(msg.get('content'),list) else []:
        if c.get('type')=='tool_result':
            cont=c.get('content')
            txt=cont if isinstance(cont,str) else ''.join(x.get('text','') for x in cont if isinstance(x,dict))
            if marker in txt: found=txt
txt=found
j=json.loads(txt)
s=j['data']['alexandria'][0]['data']['stdout']
open(out,'w').write(s); print(len(s.splitlines()),'rows')
