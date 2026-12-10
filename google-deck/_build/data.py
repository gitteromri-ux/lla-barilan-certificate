import csv,glob,re,json,os
D='/workspace/semrush_pull'
rows={}
def num(x):
    x=str(x).replace(',','').strip()
    try: return float(x)
    except: return None
for f in sorted(glob.glob(D+'/kmt_*_US.csv'))+[D+'/keyword_overview_bulk_20_terms_US.csv']:
    seed=os.path.basename(f)
    for r in csv.DictReader(open(f)):
        k=r['keyword'].strip().lower(); v=num(r['volume']) or 0
        if k in rows: continue
        rows[k]=dict(k=k,intent=r['intent'],vol=int(v),kd=num(r['kd']),cpc=num(r['cpc_usd']) or 0.0,src=seed)
BAD=r"free|cheap|salary|jobs?\b|near me|australia|nz\b|new zealand|california|texas|corpus|denver|dallas|irving|boulder|reddit|vs\b|mental|spiritual|pediatric|baby|infant|holistic|functional|integrative|iin|institute for integrative|afpa|ace\b|ace fitness|nasm|precision nutrition|wellcoach|well coach|duke|spencer|nbhwc|national board|ihpi|requirements|exam|difference|life coach|personal train|doctor|medicine|physician|clinic|supplement|perfume|cologne|nfl|nba|football|esg|champion|admin|mastiff|corporate|harvard|mayo|stanford|cornell|tufts|nesta|issa|primal|dr\.? sears|mindbodygreen|navc|\bpet\b|nubioage|ssrp|open road|board certified|accredited|\bblue\b|green|platinum|for men|golf|attorney|executive|telemedicine|hormone|nmn|senior|denver|asheville|wash park|cherry creek|littleton|centennial|new york|nyc|lifestyle longevity|virtual|personalized|performance|benefits"
GROUPS=[
 ("07","Nurse Coach Certification",["Nurse Coach","Certification"],r"\bnurse"),
 ("08","Longevity Coach Certification",["Longevity Coach","Certification"],r"longevity (coach|coaching|certif|specialist|health coach)|certified longevity|(coach|coaching|certif)\w* (for )?longevity$"),
 ("10","Health Coach Certification Online",["Online Health Coach","Certification"],r"(health|wellness).*coach.*(certif|certificate).*online|online.*(health|wellness).*coach.*(certif|certificate)"),
 ("04","Health and Wellness Coach Certification",["Health and Wellness","Coach Certification"],r"health (and|&)? ?wellness coach(ing)? (certif|certificate)|certif\w* (for|in) health and wellness coach"),
 ("03","Wellness Coach Certification",["Wellness Coach","Certification"],r"wellness coach(ing)? (certif|certificate)|certified wellness coach"),
 ("06","Health Coach Training Program",["Health Coach","Training Program"],r"health coach(ing)? training|health coach certification programs?|health coaching certification programs?"),
 ("01","Health Coach Certification",["Health Coach","Certification"],r"health coach(ing)? (certif|certificate)|certificate in health coaching"),
 ("02","Certified Health Coach",["Certified","Health Coach"],r"certified health coach|become a certified health coach|how to become a health coach"),
 ("05","Nutrition Coach Certification",["Nutrition Coach","Certification"],r"nutrition coach(ing)? (certif|certificate)|certified nutrition coach"),
 ("09","Sleep Coach Certification",["Sleep Coach","Certification"],r"sleep (coach|science coach)\w* (certif|certificate)|sleep coach"),
]
assign={g[0]:[] for g in GROUPS}
for r in sorted(rows.values(),key=lambda r:-r['vol']):
    if r['vol']<10: continue
    if re.search(BAD,r['k']): continue
    for n,name,nl,rx in GROUPS:
        if re.search(rx,r['k']):
            assign[n].append(r); break
out=[]
for n,name,nl,rx in sorted(GROUPS):
    ks=assign[n]; vol=sum(r['vol'] for r in ks); paid=[r for r in ks if r['cpc']>0]
    pv=sum(r['vol'] for r in paid); w=sum(r['vol']*r['cpc'] for r in paid)/pv if pv else 0
    kdv=[r for r in ks if r['kd'] is not None]
    out.append(dict(n=n,name=name,nl=nl,kws=ks,vol=vol,wcpc=round(w,2),value=round(sum(r['vol']*r['cpc'] for r in paid)),lead=ks[0]['k'] if ks else ''))
brands=[rows[k] for k in ['nbhwc','iin health coach','wellcoaches','precision nutrition certification','ace health coach certification','nasm wellness coach certification','spencer institute longevity coach certification','afpa holistic health coach certification'] if k in rows]
json.dump(dict(groups=out,brands=brands,bulk=[r for r in rows.values() if r['src'].startswith('keyword_overview')]),open('kw.json','w'),indent=1)
for g in out: print(g['n'],g['name'],len(g['kws']),g['vol'],g['wcpc'],g['value'],'|',g['lead'],'|',[ (r['k'],r['vol']) for r in g['kws'][:6]])
print('TOTAL',sum(g['vol'] for g in out), round(sum(g['value'] for g in out)/sum(g['vol'] for g in out if g['wcpc']),2))
for b in brands: print('brand',b)
