import json, urllib.request, time, sys
URL="https://ra.co/graphql"
H={'Content-Type':'application/json','Referer':'https://ra.co/clubs/222414','User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}
Q="""query($filters: FilterInputDtoInput, $page: Int, $pageSize: Int){ eventListings(filters:$filters, pageSize:$pageSize, page:$page){ totalResults data{ id listingDate event{ id title date startTime endTime attending contentUrl cost venue{id name} artists{name} promoters{id name} } } } }"""
rows=[];p=1
while True:
    body=json.dumps({"query":Q,"variables":{"filters":{"areas":{"eq":41},"listingDate":{"gte":sys.argv[1],"lte":sys.argv[2]}},"page":p,"pageSize":50}}).encode()
    j=json.load(urllib.request.urlopen(urllib.request.Request(URL,body,H),timeout=60))
    if 'errors' in j: print(j['errors']); break
    el=j['data']['eventListings']; rows+=el['data']; print('total',el['totalResults'],len(rows))
    if len(el['data'])<50 or len(rows)>=el['totalResults']: break
    p+=1; time.sleep(0.5)
json.dump(rows,open(sys.argv[3],'w'),ensure_ascii=False)
