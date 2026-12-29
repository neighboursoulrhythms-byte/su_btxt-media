import json,sys,collections,datetime as dt,statistics,csv
def load(fn):
    d=json.load(open(fn)); out={}
    for city,rows in d.items():
        seen={}
        for r in rows: seen[r['event']['id']]=r['event']
        out[city]=(len(rows),list(seen.values()))
    return out
def classify(e):
    if 'cancel' in e['title'].lower(): return 'cancelada',None,None
    if not e['endTime'] or not e['startTime']: return 'sin_hora',None,None
    s=dt.datetime.fromisoformat(e['startTime'][:19]); f=dt.datetime.fromisoformat(e['endTime'][:19])
    dur=(f-s).total_seconds()/3600
    if dur<=0 or dur>24: return 'mas_de_24h_o_error',s,f
    if not (s.hour>=20 or s.hour<4): return 'tardeo_o_dia',s,f
    # club night: end clock in hours after midnight of the night
    base=dt.datetime(s.year,s.month,s.day) + (dt.timedelta(days=1) if s.hour>=20 else dt.timedelta(0))
    h=(f-base).total_seconds()/3600   # hours after midnight; negative = closes before midnight
    return 'noche',s,h
def stats(fn,tag,w=None):
    res={}
    for city,(nreg,ev) in load(fn).items():
        cnt=collections.Counter(); hs=[]; rows=[]
        for e in ev:
            k,s,h=classify(e); cnt[k]+=1
            if k=='noche':
                hs.append(h); rows.append((e,h))
            if w: w.writerow([tag,city,e['id'],e['date'][:10],(e['venue'] or {}).get('name',''),e['title'],e['startTime'],e['endTime'],k,round(h,2) if k=='noche' else '',e['attending']])
        n=len(hs)
        def pct(c): return round(100*sum(1 for x in hs if c(x))/n,1) if n else 0
        ven=collections.Counter((e['venue'] or {}).get('name','?') for e,h in rows if h>=8)
        r=dict(registros=nreg,unicas=len(ev),clasif=dict(cnt),noches=n,
           media=round(statistics.mean(hs),2) if n else None, mediana=statistics.median(hs) if n else None,
           antes_3=pct(lambda x:x<3), de3a559=pct(lambda x:3<=x<6), a_las_6=pct(lambda x:6<=x<7), pasan_de_6=pct(lambda x:x>6), desde_7=pct(lambda x:x>=7), desde_8=pct(lambda x:x>=8),n_desde_8=sum(1 for x in hs if x>=8),
           exactas=collections.Counter(f"{int(x)}:{int(round((x%1)*60)):02d}" for x in hs).most_common(8),
           salas_8=ven.most_common(8))
        res[city]=r
        print(tag,city,json.dumps(r,ensure_ascii=False))
    return res
with open('noches_ra.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['periodo','zona','event_id','fecha','sala','titulo','inicio','fin','tipo','hora_cierre_h_tras_medianoche','apuntados'])
    S={'otono2026':stats('otono2026.json','otono2026',w),'otono2025':stats('otono2025.json','otono2025',w),'nochevieja2026':stats('nochevieja2026.json','nochevieja2026',w)}
json.dump(S,open('stats.json','w'),ensure_ascii=False,indent=1)
