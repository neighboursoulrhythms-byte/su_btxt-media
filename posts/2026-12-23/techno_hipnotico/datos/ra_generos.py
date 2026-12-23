"""Barrido RA GraphQL: fiestas de diciembre 2026 en Madrid (41) y Barcelona (20) con su etiqueta de género."""
import json, urllib.request, time, sys
URL="https://ra.co/graphql"
H={'Content-Type':'application/json','Referer':'https://ra.co/events/es/madrid','User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}
Q="""query($filters: FilterInputDtoInput, $page: Int, $pageSize: Int){ eventListings(filters:$filters, pageSize:$pageSize, page:$page){ totalResults data{ id listingDate event{ id title date isTicketed attending contentUrl venue{id name} genres{id name} } } } }"""
def get(area, gte, lte, page):
    body=json.dumps({"query":Q,"variables":{"filters":{"areas":{"eq":area},"listingDate":{"gte":gte,"lte":lte}},"page":page,"pageSize":50}}).encode()
    r=urllib.request.Request(URL,body,H); return json.load(urllib.request.urlopen(r,timeout=60))
out={}
for area,name in [(41,"Madrid"),(20,"Barcelona")]:
    rows=[];p=1
    while True:
        j=get(area,sys.argv[1],sys.argv[2],p)
        if 'errors' in j: print(j['errors']); break
        el=j['data']['eventListings']; rows+=el['data']
        if p==1: print(name,'total',el['totalResults'])
        if len(el['data'])<50 or len(rows)>=el['totalResults']: break
        p+=1; time.sleep(0.4)
    out[name]=rows; print(name,len(rows))
json.dump(out,open(sys.argv[3],'w'),ensure_ascii=False)
