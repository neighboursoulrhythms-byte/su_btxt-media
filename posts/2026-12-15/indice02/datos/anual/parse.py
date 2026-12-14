import json,sys,glob,csv,os
out=sys.argv[1]; files=sys.argv[2:]
rows={}
if os.path.exists(out):
    for r in csv.DictReader(open(out),delimiter='\t'): rows[(r['city'],r['id'])]=r
log=[]
for f in files:
    d=json.load(open(f))
    for res in d['data']['alexandria']:
        if 'error' in res or 'data' not in res:
            log.append((f,res.get('error'))); continue
        dd=res['data']; city=dd['area']['name']
        log.append((f,city,dd.get('page'),dd.get('count'),dd.get('total_results')))
        for e in dd['events']:
            rows[(city,e['id'])]=dict(city=city,id=e['id'],date=e['date'],start=e.get('start_time') or '',
              cost=(e.get('cost_display') or ''),attending=e.get('attending') or 0,
              venue=(e.get('venue') or {}).get('name','') if e.get('venue') else '',
              festival=e.get('is_festival'),status=e.get('status'),title=e['title'].replace('\t',' '),
              url=e['source_url'])
keys=['city','id','date','start','cost','attending','venue','festival','status','title','url']
w=csv.DictWriter(open(out,'w'),keys,delimiter='\t'); w.writeheader()
for k in sorted(rows): w.writerow(rows[k])
for l in log: print(l)
print('total rows',len(rows))
