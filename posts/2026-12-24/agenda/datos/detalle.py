import json, urllib.request, sys
URL="https://ra.co/graphql"
H={'Content-Type':'application/json','Referer':'https://ra.co/','User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}
Q="""query($id: ID!){ event(id:$id){ id title date startTime endTime cost isTicketed attending content lineup images{filename} venue{name address area{name}} artists{name contentUrl image} promoters{name} } }"""
out={}
for i in sys.argv[2:]:
    b=json.dumps({"query":Q,"variables":{"id":i}}).encode()
    j=json.load(urllib.request.urlopen(urllib.request.Request(URL,b,H),timeout=60))
    if 'errors' in j: print(i,j['errors'][0]['message'][:200]); continue
    out[i]=j['data']['event']
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
for i,e in out.items():
    print('---',i,e['title'],'|',e['startTime'],'->',e['endTime'],'|',e['cost'],'|',e['venue']['name'],'|',e['venue']['address'])
    print('   lineup:',(e['lineup'] or '').replace('\n',' / ')[:300])
    print('   ',(e['content'] or '').replace('\n',' ')[:250])
