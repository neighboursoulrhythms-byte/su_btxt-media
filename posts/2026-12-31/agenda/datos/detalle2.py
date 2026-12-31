import json, urllib.request, sys, time
URL="https://ra.co/graphql"
H={'Content-Type':'application/json','Referer':'https://ra.co/','User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}
Q="""query($id: ID!){ event(id:$id){ id title date startTime endTime cost isTicketed attending content lineup minimumAge venue{name address area{name}} artists{name contentUrl image} promoters{name} tickets(queryType: AVAILABLE){ title priceRetail validType } } }"""
out={}
for i in sys.argv[2:]:
    b=json.dumps({"query":Q,"variables":{"id":i}}).encode()
    j=json.load(urllib.request.urlopen(urllib.request.Request(URL,b,H),timeout=60))
    if 'errors' in j: print(i,j['errors'][0]['message'][:200]); continue
    out[i]=j['data']['event']; time.sleep(0.3)
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
for i,e in out.items():
    print('---',i,e['title'],'|',e['date'][:10],e['startTime'][11:16],'->',e['endTime'][:16],'|',e['cost'],'|',e['venue']['name'],'|',(e['venue']['address'] or '')[:60],'| apunt',e['attending'])
    print('   lineup:',(e['lineup'] or '').replace('\n',' / ')[:260])
    print('   tickets:',[(t['title'][:30],t['priceRetail'],t['validType'][:5]) for t in e['tickets']])
    print('   ',(e['content'] or '').replace('\n',' ')[:200])
