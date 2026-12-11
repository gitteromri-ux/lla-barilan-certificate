# ---- v4 (11 Dec 2026): two strategy areas. Executed inside render2.py, after all v3 definitions.
from groups2 import ISS as _ISS, DES as _DES, SIX as _SIX
A2_PEND_BIO=['biohacking certification','biohacking course','biohacking coach','biohacking coach certification','biohacking training','certified biohacker','biohacking instructor']
A2_PEND_LON=['longevity instructor','longevity teacher','longevity training','longevity science course']
ISSUER='Issued through Bar-Ilan Akadima and Health 360, in partnership with eTeacher, subject to final institutional approval.'
DESIG='Certified Longevity and Lifelong Wellbeing Advisor (proposed designation)'
def _kmt(fn):
    out={}
    for r in csv.DictReader(open('/workspace/semrush_pull/'+fn)):
        out[r['keyword']]=dict(k=r['keyword'],vol=int(float(r['volume'])),kd=None if r['kd'] in ('?','n/a','') else float(r['kd']),cpc=float(r['cpc_usd']))
    return out
_course=_kmt('kmt_longevity_course_US.csv')
G08=GR['08']['kws']
A2_CERT=[r for r in G08 if re.search(r'certif|certified',r['k'])]
A2_COACH=[r for r in G08 if r not in A2_CERT]
A2_COURSE=[_course[k] for k in ['longevity courses','longevity courses online','longevity online course','longevity course','longevity nutrition course']]
A2_ZERO=['longevity coach training','how to become a longevity coach','longevity coach certificate','longevity coach online']  # Semrush volume 0 (raw/b1.txt #0 line, bulk CSV)
A2_BRAND=[('spencer institute longevity coach certification',90,15,4.14),('longevity course harvard',30,45,4.40),('harvard longevity course',30,None,0.0),('stanford longevity course',10,None,0.0)]
def _vol(L): return sum(r['vol'] for r in L)
def _val(L): return sum(r['vol']*r['cpc'] for r in L if r['cpc'])
def _w(L):
    p=[r for r in L if r['cpc']]; return _val(p)/_vol(p) if p else 0
A2_ALL=A2_CERT+A2_COACH+A2_COURSE
A1=[g for g in groups if g['n']!='08']
A1V=sum(g['vol'] for g in A1); A1VAL=sum(g['value'] for g in A1)
A1W=A1VAL/sum(sum(r['vol'] for r in g['kws'] if r['cpc']) for g in A1)
PULL2='Semrush US database · pulled 10 Dec 2026, 11:06–11:13 Israel time · biohacking and instructor terms not yet pulled (see slide 15)'
def S_title(img):
    return f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div style="position:absolute;left:64px;top:140px;width:640px"><div class="k">Google Ads · Search campaign strategy · US</div>
<h1 style="font-size:44px">Professional Certificate in Longevity and Lifelong Wellbeing Advisory Practice<br><span class="a">search strategy and ad previews.</span></h1>
<div class="sub" style="font-size:17px">For professionals who want to become a {DESIG}. {ISSUER}</div></div>
<img src="{img}" style="position:absolute;right:40px;top:200px;width:700px;border-radius:10px">
<div class="foot" style="bottom:40px"><span><b style="color:#4285f4">G</b> Search · Sponsored</span><span>Two strategy areas · Semrush US data · 10 direct competitors · 10 ad groups · 20 mockups · December 2026</span></div></body></html>'''
def S_insight():
    items=[('health coach certification',0),('nbhwc',0),('certified health coach',0),('wellness coach certification',0),('nutrition coach certification',0),('longevity coach certification',1),('longevity certification',1)]
    mx=4400; rows=''
    for k,l in items:
        r=bulk[k]; w=max(6,int(620*r['vol']/mx))
        rows+=f'<div style="display:flex;align-items:center;gap:14px;margin:7px 0"><div style="width:280px;font-family:Menlo,monospace;font-size:14px;color:{"#b26b00" if l else "#1a1aff"}">{k}</div><div class="bar {"l" if l else ""}" style="width:{w}px"></div><div style="font-weight:800;font-size:17px">{f0(r["vol"])}</div><div style="color:#7a818d;font-size:13px">CPC {money(r["cpc"])} · KD {int(r["kd"])}%</div></div>'
    return page('01 · The key finding',f'''<h1 style="font-size:38px">US demand is in <span class="a">health coach</span> searches, not "longevity".</h1>
<div class="card" style="margin-top:14px">{rows}<div class="sub" style="font-size:15px;margin-top:10px">Monthly US searches. "Longevity coach certification" gets 50 a month and "longevity certification" 40, versus 4,400 for "health coach certification". All 18 longevity-coach terms together total 520 a month.</div></div>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:12px">
<div class="card" style="padding:14px 20px;border-top:4px solid #1a1aff"><div class="lab">Strategy · Area 1 · Primary scale engine</div><div style="font-size:15px;margin-top:4px">Buy the health and wellness coach demand, and sell the longevity specialty in the ad.</div></div>
<div class="card" style="padding:14px 20px;border-top:4px solid #f5a623"><div class="lab">Strategy · Area 2 · Direct category capture</div><div style="font-size:15px;margin-top:4px">Own every search from people who want to become longevity or biohacking certified, and win on value against direct competitors.</div></div></div>''',PULL)
def S_two():
    def li(L): return ''.join(f'<li>{x}</li>' for x in L)
    a1=[f'Who: US professionals. 3.47M registered nurses, 388,400 fitness trainers, 86,300 dietitians and nutritionists, 11,490 board-certified health coaches',
        f'What we buy: health, wellness, nutrition, nurse, sleep and online health coach searches. 9 of the 10 ad groups',
        f'Demand: <b>{f0(A1V)}</b> US searches a month, weighted CPC <b>{money(A1W)}</b> <span style="color:#b26b00">ESTIMATE</span>',
        'Ad message: lead with the longevity specialty ("Add a Longevity Specialty")',
        'Role: volume. Most applications are expected to come from here']
    a2=[f'Who: people searching to become longevity certified, a longevity coach, instructor or teacher, or biohacking certified',
        f'What we buy: ad group 08 (longevity coach) plus new longevity-course, instructor and biohacking groups',
        f'Measured demand: <b>{f0(_vol(A2_ALL))}</b> US searches a month, weighted CPC <b>{money(_w(A2_ALL))}</b> <span style="color:#b26b00">ESTIMATE</span>. Biohacking and instructor terms not yet pulled',
        'Ad message: live and instructor-led versus self-paced $87–$579 certificates; a longevity specialty versus $4,900–$5,500 general coach cohorts',
        'Role: exact-fit intent. Bid for the top position on every term']
    return page('02 · Two winning strategy areas',f'''<h1 style="font-size:38px">One campaign, <span class="a">two winning strategy areas.</span></h1>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:14px">
<div class="card" style="border-top:5px solid #1a1aff"><div class="lab" style="color:#1a1aff">Area 1</div><div style="font-weight:800;font-size:22px;line-height:1.2;margin:2px 0 6px">Health and wellness coach demand<br><span style="font-weight:600;font-size:16px;color:#5b6474">Primary scale engine</span></div><ul style="font-size:14px">{li(a1)}</ul></div>
<div class="card" style="border-top:5px solid #f5a623"><div class="lab" style="color:#b26b00">Area 2 · New</div><div style="font-weight:800;font-size:22px;line-height:1.2;margin:2px 0 6px">Longevity, biohacking and instructor certification demand<br><span style="font-weight:600;font-size:16px;color:#5b6474">Direct category capture</span></div><ul style="font-size:14px">{li(a2)}</ul></div></div>
<div class="sub" style="font-size:12.5px;margin-top:10px">ESTIMATE: weighted CPC = Σ(volume × CPC) ÷ Σ volume of terms with a CPC. Area 1 = ad groups 01–07, 09, 10 ({f0(A1V)} = {f0(TV)} − 520). Area 2 measured = ad group 08 (520) + {_vol(A2_COURSE)} longevity-course searches. Audience: bls.gov/ooh, NBHWC 2025 survey.</div>''',PULL)
def S_data():
    return page('03 · Data source and limits',f'''<h1 style="font-size:40px">Every keyword number is <span class="a">Semrush, US database.</span></h1>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:16px">
<div class="card"><div class="lab">Used</div><ul style="font-size:15px"><li>Keyword Overview (bulk): US volume, KD, CPC for 20 seed terms</li><li>Keyword Magic Tool: 12 seed expansions, about 2,000 rows</li><li>Domain Overview (US): organic traffic of spencerinstitute.com</li><li>Advertising Research (US, desktop, 9 Dec 2026): other advertisers on our terms and their ad copies</li><li>Pulled 10 Dec 2026, 11:06–11:13 Israel time</li></ul></div>
<div class="card warn"><div class="lab">Limits</div><ul style="font-size:15px"><li>Advertiser data: Semrush shows no advertisers for "health coach certification" itself, and most of our terms have none listed</li><li>Competition-density figures, except for 2 terms</li><li>Google Keyword Planner (no Google Ads account)</li><li>Rows with 10–20 searches for the big seeds are only partly transcribed, so group totals are a floor</li><li>Area 2: biohacking and longevity instructor/teacher terms are not yet pulled. No number is shown for them</li></ul></div></div>
<div class="sub" style="font-size:14px;margin-top:14px">Category and market figures come from the cited public pages listed on the sources slide. Anything calculated is labelled ESTIMATE with its formula.</div>''')
def S_structure():
    def row(g,a):
        c='#1a1aff' if a==1 else '#b26b00'
        return f'<tr><td><b style="color:#1a1aff">{g["n"]}</b></td><td><b style="color:{c}">Area {a}</b></td><td>{g["name"]}</td><td class="m">"{g["lead"]}"</td><td>{len(g["kws"])}</td><td><b>{f0(g["vol"])}</b></td><td>{money(g["wcpc"])}</td></tr>'
    rows=''.join(row(g,2 if g['n']=='08' else 1) for g in groups)
    return page('11 · Campaign structure · both areas',f'''<h1 style="font-size:34px">10 ad groups in two areas, built from <span class="a">real US demand.</span></h1>
<div class="card" style="padding:8px 18px;margin-top:8px"><table style="font-size:13px"><tr><th>#</th><th>Area</th><th>Ad group</th><th>Lead keyword</th><th>Keywords</th><th>US vol / mo</th><th>Weighted CPC*</th></tr>{rows}
<tr><td></td><td></td><td><b>Area 1 · 9 groups</b></td><td></td><td>{sum(len(g["kws"]) for g in A1)}</td><td><b>{f0(A1V)}</b></td><td><b>{money(A1W)}</b></td></tr>
<tr><td></td><td></td><td><b>Total</b></td><td></td><td>{sum(len(g["kws"]) for g in groups)}</td><td><b>{f0(TV)}</b></td><td><b>{money(WCPC)}</b></td></tr></table></div>
<div class="sub" style="font-size:12.5px;margin-top:6px">*ESTIMATE: weighted CPC = Σ(volume × CPC) ÷ Σ volume of keywords with a CPC. n/a* = Semrush shows no CPC for that term. Phrase match, US only, English, Search network only. Area 2 adds new ad groups beyond 08: see slide 17.</div>''',PULL)
def _a2rows(L,extra=''):
    return ''.join(f'<div style="display:flex;gap:8px;padding:3.5px 0;border-top:1px solid #f0f1f4;font-size:12.5px"><div style="flex:1;font-family:Menlo,monospace;font-size:11.5px;color:#1a1aff">{r["k"]}</div><div style="width:34px;text-align:right;font-weight:800">{f0(r["vol"])}</div><div style="width:52px;text-align:right;font-weight:800">{money(r["cpc"])}</div><div style="width:34px;text-align:right;color:#7a818d">{"–" if r["kd"] is None else str(int(r["kd"]))+"%"}</div></div>' for r in L)+extra
A2H='<div style="display:flex;gap:8px;font-size:9.5px;letter-spacing:.12em;text-transform:uppercase;color:#7a818d;font-weight:600;padding:4px 0 3px"><div style="flex:1">Search term</div><div style="width:34px;text-align:right">Vol</div><div style="width:52px;text-align:right">CPC</div><div style="width:34px;text-align:right">KD</div></div>'
def _a2col(title,L,note=''):
    return f'<div class="card" style="padding:12px 16px"><div class="lab">{title}</div><div style="font-size:13px;margin:2px 0 2px"><b>{f0(_vol(L))}</b> / mo · weighted CPC <b>{money(_w(L))}</b> <span style="color:#b26b00;font-size:11px">ESTIMATE</span></div>{A2H}{_a2rows(L)}{note}</div>'
def S_a2_demand():
    zero='<div style="font-size:11px;color:#7a818d;margin-top:5px">Semrush shows 0 US searches: '+', '.join(f'"{k}"' for k in A2_ZERO)+'</div>'
    pend=''.join(f'<span class="pill" style="background:#fff3df;color:#8a5300">{k}</span>' for k in A2_PEND_BIO+A2_PEND_LON)
    return page('15 · Area 2 · Demand · Semrush US',f'''<h1 style="font-size:30px;margin:6px 0 8px">Area 2: people searching to <span class="a">become longevity certified.</span></h1>
<div class="grid" style="grid-template-columns:1fr 1fr 1fr;gap:12px">{_a2col('Longevity certification',A2_CERT)}{_a2col('Longevity coach and instructor training',A2_COACH,zero)}{_a2col('Longevity courses (new ad group)',A2_COURSE)}</div>
<div class="card warn" style="margin-top:10px;padding:10px 18px"><div class="lab">Not yet pulled · no number shown</div><div style="margin-top:4px">{pend}</div><div class="sub" style="font-size:11.5px;margin-top:4px">The Semrush connector returned "no API units left" on 11 Dec 2026, so these terms have no verified US volume, CPC or KD yet. Nothing here is estimated. Pull them before launch, then size the biohacking group.</div></div>''','Semrush US, Keyword Magic Tool, pulled 10 Dec 2026 11:06–11:13 Israel time (kmt_longevity_certification, kmt_longevity_coach, kmt_longevity_course). KD "–" = Semrush shows n/a. Volumes per month.')
def S_a2_price():
    P={p['program'].split(';')[0]:p for p in DIRECT}
    bands=[('Under $600','Efficient Coach $87 · Spencer $579 · NESTA $579','Self-paced longevity-branded certifications, about 20–60 hours. Content leans on biohacking.',['Live online lessons with an instructor, not self-paced video','Six courses, then a supervised practicum and capstone','Issued through Bar-Ilan Akadima and Health 360, in partnership with eTeacher']),
           ('$1,000–$2,400','Stanford $1,000 · Harvard Medical School $2,400','Short online courses from university brands.',['A full professional pathway, not a single short course','30 live online lessons of 90 minutes','Leads to the proposed designation, Certified Longevity and Lifelong Wellbeing Advisor']),
           ('$4,900–$5,500','Mayo $4,900 · Duke $5,500 · Human Longevity Institute $5,500','Cohort and practitioner programs, mostly general health and wellness coaching.',['A longevity and lifelong wellbeing specialty, not general coaching','Live online, one 90-minute lesson a week','Built for professionals who already coach, nurse, train or advise'])]
    c=''.join(f'<div class="card" style="padding:14px 18px"><div style="font-weight:800;font-size:22px;color:#1a1aff">{a}</div><div style="font-size:13px;margin-top:4px">{b}</div><div style="font-size:12px;color:#5b6474;margin-top:4px">{d}</div><div class="lab" style="margin-top:10px;color:#b26b00">How we compete</div><ul style="font-size:13px;margin-top:2px">{"".join(f"<li>{x}</li>" for x in L)}</ul></div>' for a,b,d,L in bands)
    return page('16 · Area 2 · Competitive price position',f'''<h1 style="font-size:32px;margin:6px 0 8px">Two extremes to beat: <span class="a">$87–$579 self-paced certificates, and $4,900–$5,500 cohorts.</span></h1>
<div class="grid" style="grid-template-columns:repeat(3,1fr);gap:12px">{c}</div>
<div class="card" style="margin-top:10px;padding:10px 18px"><div class="lab">Our program, as stated on the site</div><div style="font-size:13.5px;margin-top:3px">Professional Certificate in Longevity and Lifelong Wellbeing Advisory Practice. Six courses, 30 live online lessons of 90 minutes, a supervised practicum and capstone. {DESIG}. {ISSUER}</div>
<div class="sub" style="font-size:11.5px;margin-top:4px">No price is shown for our program in this deck or in the ads. Ads make no income, discount, approval or recognition claims and do not name competitors.</div></div>''','Competitor prices: published list or current offer, checked 10 Dec 2026 (competitors.json). Program facts: our site (six courses, 30 live online lessons of 90 minutes, practicum and capstone).')
def S_a2_groups():
    gs=[('A2·1','Longevity Certification','"longevity certification"',f'{f0(_vol(A2_CERT))}',money(_w(A2_CERT)),'Ad group 08 terms'),
        ('A2·2','Longevity Coach and Instructor Training','"longevity coach"',f'{f0(_vol(A2_COACH))}',money(_w(A2_COACH)),'Ad group 08 terms; instructor and teacher terms after the pull'),
        ('A2·3','Longevity Courses','"longevity courses"',f'{f0(_vol(A2_COURSE))}',money(_w(A2_COURSE)),'New'),
        ('A2·4','Biohacking Certification and Courses','"biohacking certification"','not pulled','not pulled','New. Size after the Semrush pull'),
        ('A2·5','Competitor-name test (phase 2)','"spencer institute longevity coach certification"',f0(sum(b[1] for b in A2_BRAND)),'$4.14–$4.40','After a legal check. No competitor names in ad text')]
    rows=''.join(f'<tr><td><b style="color:#b26b00">{a}</b></td><td>{b}</td><td class="m">{c}</td><td><b>{d}</b></td><td>{e}</td><td style="font-size:11.5px;color:#5b6474">{f}</td></tr>' for a,b,c,d,e,f in gs)
    ads=[('A2·1 · "longevity certification"',['Longevity Advisory Training','Six Courses Plus Practicum','Online, Instructor-Led'],[PN,_DES]),
         ('A2·2 · "longevity coach"',['Train as a Longevity Advisor','30 Live Online Lessons','Supervised Practicum'],[_SIX,_ISS]),
         ('A2·4 · "biohacking certification"',['Evidence-Based Longevity','Live, Instructor-Led Training','Go Beyond Biohacking'],[PN,_ISS])]
    for _,h,d in ads:
        assert all(len(x)<=30 for x in h) and all(len(x)<=90 for x in d),(h,d)
    adc=''.join(f'<div class="card" style="padding:10px 14px"><div class="lab" style="font-size:9.5px">{t}</div><div style="color:#1a0dab;font-weight:700;font-size:14px;margin:3px 0;line-height:1.25">{" | ".join(h)}</div><div style="font-size:11.5px;color:#4d5156;line-height:1.35">{" ".join(d)}</div></div>' for t,h,d in ads)
    return page('17 · Area 2 · Ad groups, bidding and ads',f'''<h1 style="font-size:30px;margin:6px 0 8px">Area 2: bid for the top spot on <span class="a">every exact-fit search.</span></h1>
<div class="card" style="padding:6px 16px"><table style="font-size:12.5px"><tr><th>#</th><th>Ad group</th><th>Lead keyword</th><th>US vol / mo</th><th>CPC*</th><th>Note</th></tr>{rows}</table></div>
<div class="grid" style="grid-template-columns:1fr 1fr 1fr;gap:10px;margin-top:10px">{adc}</div>
<div class="sub" style="font-size:11.5px;margin-top:8px">Bidding: phrase and exact match, top-of-page target, max CPC near each term's Semrush CPC. Measured Area 2 demand is small ({f0(_vol(A2_ALL))} a month), so full coverage is affordable: Σ(volume × CPC) = <b>${_val(A2_ALL):,.0f}</b> a month <span style="color:#b26b00">ESTIMATE</span>, an upper bound that assumes every search is clicked. Budget: starts inside the $6,000 plan, raised once biohacking volumes are known. *Weighted CPC ESTIMATE = Σ(volume × CPC) ÷ Σ volume of terms with a CPC. Ad text: headlines ≤ 30 characters, descriptions ≤ 90.</div>''','Semrush US, 10 Dec 2026 (KMT longevity seeds; brand terms from the bulk and KMT files).')
_S_sources_v3=S_sources
def S_sources():
    h=_S_sources_v3()
    return h.replace('<li>Competitor program details','<li>Area 2 (slides 15–17): Semrush US longevity seeds, 10 Dec 2026; program facts from our site</li><li>Competitor program details',1).replace('<li>Replace the 3–6%','<li>Pull biohacking and longevity instructor terms in Semrush (Area 2)</li><li>Replace the 3–6%',1)
RENUM=[('02 · Data source and limits','03 · Data source and limits'),('03 · Audience: professionals, US','04 · Area 1 · Audience: professionals, US'),('04 · Keyword universe','05 · Keyword universe'),('05 · Longevity terms, in detail','06 · Area 2 · Longevity terms, in detail'),('06 · Direct competitors','07 · Direct competitors'),('07 · Cost per click, per search term (1/2)','08 · Area 1 · Cost per click, per search term (1/2)'),('08 · Cost per click, per search term (2/2)','09 · Area 2 · Cost per click, per search term (2/2)'),('09 · Ads currently running on our search terms','10 · Area 1 · Ads currently running on our search terms'),('11 · Budget scenarios','12 · Budget scenarios'),('12 · Exclusions and negatives','13 · Exclusions and negatives'),('13 · Category research · market signals','14 · Category research · market signals')]
def renum(h):
    for a,b in RENUM:
        if f'<div class="k">{a}' in h: return h.replace(f'<div class="k">{a}',f'<div class="k">{b}',1)
    return h
