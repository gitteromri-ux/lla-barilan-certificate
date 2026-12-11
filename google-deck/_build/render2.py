import json, os, sys, shutil, re, html as H
from playwright.sync_api import sync_playwright
from groups2 import G, COMP, PN
src=open('/workspace/gdeck/build_src/render.py').read()
CSS=re.search(r"CSS='''(.*?)'''",src,re.S).group(1)
CSS+='''.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:12px}
.pc{background:#fff;border-radius:12px;box-shadow:0 10px 30px rgba(15,18,30,.07);padding:14px 16px;font-size:12.5px;line-height:1.38;height:292px;overflow:hidden}
.pc .t{font-weight:800;font-size:14.5px;line-height:1.2;margin-bottom:2px}.pc .i{color:#5b6474;font-size:12px;margin-bottom:6px}
.pc .r{display:flex;gap:8px;padding:2.5px 0;border-top:1px solid #f0f1f4}.pc .r b{width:74px;flex:none;color:#7a818d;font-size:10px;letter-spacing:.12em;text-transform:uppercase;padding-top:2px}
.pc .p{color:#1a1aff;font-weight:800}.pc .u{color:#9aa0ab;font-size:10.5px;margin-top:4px;word-break:break-all}
.bar{height:22px;background:#1a1aff;border-radius:4px}.bar.l{background:#f5a623}
.src{font-size:11px;color:#7a818d;margin-top:8px}'''
PULL='Semrush US database · pulled 10 Dec 2026, 11:06–11:13 Israel time (trial account, read from tables)'
DOM='longevitylifeacademy.com/certificate'
KW=json.load(open('kw.json')); GR={g['n']:g for g in KW['groups']}
comps=json.load(open('/workspace/gdeck/research/competitors.json'))['programs']
FOOT=f'<div class="foot"><span>{PN}</span><span>Google Ads · Search strategy · Dec 2026</span></div>'
def page(k,body,src=''):
    s=f'<div class="src" style="position:absolute;left:80px;right:80px;bottom:44px">{src}</div>' if src else ''
    return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="wrap"><div class="k">{k}</div>{body}</div>{s}{FOOT}</body></html>'
def f0(x): return f'{x:,.0f}'
def money(x): return f'${x:,.2f}' if x else 'n/a*'
def ad(g,mode):
    gr=GR[g['n']]
    sl=[(g['h'][1],g['d'][2]),(g['h'][2],g['d'][3]),(g['h'][3],"Six courses. Supervised practicum and capstone."),(g['h'][4],"Admission for relevant professionals. Apply now.")]
    c=COMP[g['comp']]
    return dict(n=g['n'],name=gr['name'],nameLines=gr['nl'],query=g['q'],domainShown=DOM+' (placeholder)',
      headline=f"{g['h'][0]} — {g['h'][1]}",desc=f"{g['d'][0]} {g['d'][1]}",descShort=g['d'][0],
      sitelinks=[dict(t=a,d=b) for a,b in sl],tabs=["All","News","Videos","Books","Forums","Images","More"],
      counts=dict(results='',secs=''),competitor=dict(zip(['name','host','heading','snippet'],c)),match='Phrase',mode=mode)
def mobile_meta_extra(g):
    gr=GR[g['n']]; k=[r for r in gr['kws'] if r['k']==g['q']]
    r=k[0] if k else gr['kws'][0]
    return f'''<div class="meta-row"><div class="k">US vol</div><div class="v">{f0(r["vol"])} / mo</div></div><div class="meta-row"><div class="k">CPC</div><div class="v">{money(r["cpc"])}</div></div><div class="meta-row"><div class="k">Group</div><div class="v">{f0(gr["vol"])} searches · avg {money(gr["wcpc"])}</div></div>'''
# ---------- data
groups=KW['groups']; TV=sum(g['vol'] for g in groups); TVAL=sum(g['value'] for g in groups)
WCPC=TVAL/sum(g['vol'] for g in groups if g['wcpc'])
import csv
bulk={r['keyword']:dict(k=r['keyword'],vol=int(float(r['volume'])),kd=float(r['kd']) if r['kd'] not in ('n/a','') else 0,cpc=float(r['cpc_usd']),intent=r['intent']) for r in csv.DictReader(open('/workspace/semrush_pull/keyword_overview_bulk_20_terms_US.csv'))}
def S_title(img):
    return f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div style="position:absolute;left:64px;top:140px;width:640px"><div class="k">Google Ads · Search campaign strategy · US</div>
<h1 style="font-size:44px">Professional Certificate in Longevity and Lifelong Wellbeing Advisory Practice<br><span class="a">search strategy and ad previews.</span></h1>
<div class="sub" style="font-size:17px">For professionals who want to become a Certified Longevity and Lifelong Wellbeing Advisor (proposed designation). Issued through Bar-Ilan Akadima and Health 360, in partnership with eTeacher, subject to final institutional approval.</div></div>
<img src="{img}" style="position:absolute;right:40px;top:200px;width:700px;border-radius:10px">
<div class="foot" style="bottom:40px"><span><b style="color:#4285f4">G</b> Search · Sponsored</span><span>Semrush US data · 10 direct competitors · 10 ad groups · 20 mockups · December 2026</span></div></body></html>'''
def S_insight():
    items=[('health coach certification',0),('nbhwc',0),('certified health coach',0),('wellness coach certification',0),('nutrition coach certification',0),('longevity coach certification',1),('longevity certification',1)]
    mx=4400; rows=''
    for k,l in items:
        r=bulk[k]; w=max(6,int(620*r['vol']/mx))
        rows+=f'<div style="display:flex;align-items:center;gap:14px;margin:7px 0"><div style="width:280px;font-family:Menlo,monospace;font-size:14px;color:{"#b26b00" if l else "#1a1aff"}">{k}</div><div class="bar {"l" if l else ""}" style="width:{w}px"></div><div style="font-weight:800;font-size:17px">{f0(r["vol"])}</div><div style="color:#7a818d;font-size:13px">CPC {money(r["cpc"])} · KD {int(r["kd"])}%</div></div>'
    return page('01 · The key finding',f'''<h1 style="font-size:40px">US demand is in <span class="a">health coach</span> searches, not "longevity".</h1>
<div class="card" style="margin-top:14px">{rows}<div class="sub" style="font-size:15px;margin-top:10px">Monthly US searches. "Longevity coach certification" gets 50 a month and "longevity certification" 40, versus 4,400 for "health coach certification". All 18 longevity-coach terms together total 520 a month.<br><b>Strategy:</b> buy the health and wellness coach demand, and sell the longevity specialty in the ad.</div></div>''',PULL)
def S_data():
    return page('02 · Data source and limits',f'''<h1 style="font-size:40px">Every keyword number is <span class="a">Semrush, US database.</span></h1>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:16px">
<div class="card"><div class="lab">Used</div><ul style="font-size:15px"><li>Keyword Overview (bulk): US volume, KD, CPC for 20 seed terms</li><li>Keyword Magic Tool: 12 seed expansions, about 2,000 rows</li><li>Domain Overview (US): organic traffic of spencerinstitute.com</li><li>Advertising Research (US, desktop, 9 Dec 2026): other advertisers on our terms and their ad copies</li><li>Pulled 10 Dec 2026, 11:06–11:13 Israel time</li></ul></div>
<div class="card warn"><div class="lab">Limits</div><ul style="font-size:15px"><li>Advertiser data: Semrush shows no advertisers for "health coach certification" itself, and most of our terms have none listed</li><li>Competition-density figures, except for 2 terms</li><li>Google Keyword Planner (no Google Ads account)</li><li>Rows with 10–20 searches for the big seeds are only partly transcribed, so group totals are a floor</li></ul></div></div>
<div class="sub" style="font-size:14px;margin-top:14px">Category and market figures come from the cited public pages listed on the sources slide. Anything calculated is labelled ESTIMATE with its formula.</div>''')
def S_audience():
    return page('03 · Audience: professionals, US',f'''<h1 style="font-size:38px">Who we sell to, and <span class="a">how many there are.</span></h1>
<div class="grid" style="grid-template-columns:repeat(4,1fr);margin-top:14px">
{''.join(f'<div class="card"><div class="lab">{a}</div><div class="big">{b}</div><div style="font-size:14px">{c}</div></div>' for a,b,c in [('Registered nurses','3.47M','US jobs 2025 · median $97,550 · +6% to 2035'),('Fitness trainers','388,400','US jobs 2025 · median $47,160 · +7%'),('Dietitians and nutritionists','86,300','US jobs 2025 · median $76,400 · +8%'),('Board-certified health coaches','11,490','NBC-HWC holders, NBHWC 2025 survey')])}</div>
<div class="card" style="margin-top:14px"><div class="lab">Board-certified coach profile (NBHWC 2025, n=2,328)</div><ul style="font-size:15px"><li>92% women; over 60% aged 45–64; 54% hold a master's or higher</li><li>58% self-employed; 22% work in healthcare organizations</li><li>Median $40 an hour; 36% earn under $10,000 a year from coaching; 45% are dissatisfied with pay</li><li>Other credentials held: 29% fitness, 8% nursing, 6% nutrition</li></ul></div>''','Sources: bls.gov/ooh (registered-nurses, fitness-trainers-and-instructors, dietitians-and-nutritionists) · nbhwc.org NBHWC-Annual-Survey-Report-2025.pdf')
def S_universe():
    allk=[]
    for g in groups:
        for r in g['kws']: allk.append((r,g['n']))
    top=sorted(allk,key=lambda x:-x[0]['vol'])[:20]
    rows=''.join(f'<tr><td class="m" style="padding:3px 10px">{r["k"]}</td><td style="padding:3px 10px">{n}</td><td style="padding:3px 10px"><b>{f0(r["vol"])}</b></td><td style="padding:3px 10px">{money(r["cpc"])}</td><td style="padding:3px 10px">{"" if r["kd"] is None else str(int(r["kd"]))+"%"}</td><td style="padding:3px 10px">{r["intent"]}</td></tr>' for r,n in top)
    return page('04 · Keyword universe · top 20 by US volume',f'''<h1 style="font-size:30px;margin:6px 0 8px">{len(allk)} keywords in 10 ad groups: <span class="a">{f0(TV)} US searches a month.</span></h1>
<div class="card" style="padding:8px 18px"><table style="font-size:12.5px"><tr><th>Keyword</th><th>Ad group</th><th>US vol / mo</th><th>CPC (USD)</th><th>KD</th><th>Intent</th></tr>{rows}</table></div>''',PULL)
def S_longevity():
    g=GR['08']; rows=''.join(f'<tr><td class="m" style="padding:3px 10px">{r["k"]}</td><td style="padding:3px 10px">{f0(r["vol"])}</td><td style="padding:3px 10px">{money(r["cpc"])}</td></tr>' for r in g['kws'][:14])
    return page('05 · Longevity terms, in detail',f'''<h1 style="font-size:36px">Longevity coach searches: <span class="a">{f0(g["vol"])} a month in total.</span></h1>
<div class="grid" style="grid-template-columns:1.2fr 1fr"><div class="card" style="padding:8px 18px"><table style="font-size:13px"><tr><th>Keyword</th><th>US vol / mo</th><th>CPC</th></tr>{rows}</table></div>
<div class="card"><div class="lab">What it means</div><ul style="font-size:15.5px"><li>Small but exact-fit: keep it as its own ad group with every longevity term</li><li>Average CPC {money(g["wcpc"])}, below the {money(WCPC)} account average</li><li>The category is unclaimed: low-cost sellers (Spencer, NESTA) own it organically, and spencerinstitute.com shows 0 paid keywords</li><li>Most scale must come from health and wellness coach terms</li></ul></div></div>''',PULL)
def S_brands():
    dom=[l.split(',') for l in open('/workspace/semrush_pull/competitor_domain_overview_US.csv').read().strip().split('\n')[1:]]
    cards=''.join(f'<div class="pc" style="height:auto"><div class="t">{d[0].split(" (")[0]}</div><div class="r"><b>Organic US</b>{d[2]} visits/mo</div><div class="r"><b>Paid US</b>{d[3]} visits/mo</div><div class="r"><b>Paid kws</b>{d[5]}</div><div class="r"><b>Auth.</b>{d[1]}</div></div>' for d in dom if d[2]!='n/a')
    b=''.join(f'<span class="pill">{r["k"]} · {f0(r["vol"])} · {money(r["cpc"])}</span>' for r in KW['brands'])
    return page('06 · Competitors in search · Semrush US',f'''<h1 style="font-size:34px">Competitors win on <span class="a">organic search. Paid traffic is small.</span></h1>
<div class="cards" style="grid-template-columns:repeat(6,1fr)">{cards}</div>
<div class="card" style="margin-top:14px"><div class="lab">Competitor brand searches (US vol / mo · CPC). We don't bid on these in phase 1</div><div style="margin-top:6px">{b}</div>
<div class="sub" style="font-size:13px;margin-top:8px">Estimated monthly Google Ads spend and ad copies are on the next slide (Semrush estimate, US desktop, 9 Dec 2026). Duke's Semrush profile shows a spam warning and no data.</div></div>''',PULL)

def S_adspend():
    rows=[l.split(',') for l in open('/workspace/semrush_pull/ads/summary.csv').read().strip().split('\n')[1:]]
    note={'mindbodygreen.com':'mostly supplement ads','lifestylemedicine.org':'mostly job-board ads','nbhwc.org':'no paid data','spencerinstitute.com':'no paid data'}
    cards=''.join(f'<div class="pc" style="height:auto;padding:10px 12px"><div class="t" style="font-size:13px">{r[0]}</div><div class="r"><b>Est. spend</b><span class="p">{r[3]} / mo</span></div><div class="r"><b>Paid kws</b>{r[1]}</div><div class="r"><b>Paid US</b>{r[2]}</div>{f'<div style="font-size:11px;color:#b26b00;margin-top:2px">{note[r[0]]}</div>' if r[0] in note else ''}</div>' for r in rows)
    return page('07 · Competitor Google Ads spend · Semrush US',f'''<h1 style="font-size:34px">Core coach schools spend <span class="a">about $3,260 a month</span> on Google Ads.</h1>
<div class="cards" style="grid-template-columns:repeat(5,1fr)">{cards}</div>
<div class="card" style="margin-top:12px;padding:14px 22px"><div class="lab">What it means · ESTIMATE</div><ul style="font-size:15px"><li>Core coach schools: IIN $929 + Precision Nutrition $1.4K + ACE $711 + Health Coach Institute $155 + Wellcoaches $62 + FMCA $3 = <b>$3,260 a month</b> (ESTIMATE, sum of Semrush estimates)</li><li>mindbodygreen ($1.9K) and ACLM ($1.2K) mostly advertise supplements and jobs, so they are left out of the category total</li><li>Our recommended $6,000 would likely be the largest single bidder in this category (ESTIMATE). Semrush's spend is estimated from paid clicks × CPC, and real bids change daily</li></ul></div>''','Semrush estimate, US desktop, 9 Dec 2026 · Advertising Research summary (ads/summary.csv)')
def S_admsg():
    q=[('IIN','"NBHWC-Approved Program - Become A Wellness Coach"','"… Flexible, expert-led, designed for ROI. Build a business you believe in with support at every step. HSA & FSA Eligible. Grants Available."','NBHWC-approved, grants, HSA/FSA'),
       ('IIN','"Integrative Nutrition® - Integrative Nutrition Course"','"… an accredited coaching certification. Become a certified health coach & help others live healthier, happier lives. Grants Available. Classes Start Nov 16th."','Accredited, grants, start date'),
       ('Health Coach Institute','"Health Coach Institute - Be Certified in Just 6 Months"','"CCE Accredited by the International Coach Federation (ICF). 100% Online. Get Info!"','ICF accreditation, speed'),
       ('Health Coach Institute','"Become a Life Coach"','"… Get Certified As a Health & Life Coach… Earn $100–$150 Per Hour."','Income claim'),
       ('ACE','"Register for your exam - Resources and tips"','"Earn a respected credential with the NCCA-accredited ACE Certification exam."','NCCA accreditation'),
       ('ACE','"Group Fitness Certification Online , Black Friday Savings , 50%..."','"Every ACE Pro Is Part of Something Bigger—Join Them Today. ACE Is a Nonprofit That Funds..."','Discount, community'),
       ('Precision Nutrition','"Precision Nutrition Certification - Online at your own pace"','(no description shown)','Self-paced, own pace'),
       ('Wellcoaches','"Health and Wellness Coach National Certification - Health..."','(no description shown)','National certification')]
    cards=''.join(f'<div class="pc" style="height:auto;padding:10px 14px;font-size:12px"><div style="display:flex;justify-content:space-between"><span class="lab" style="font-size:10px">{a}</span><span class="pill" style="margin:0;font-size:10.5px">{d}</span></div><div style="font-weight:700;color:#1a0dab;margin:4px 0">{H.escape(b)}</div><div style="color:#4d5156">{H.escape(c)}</div></div>' for a,b,c,d in q)
    gap='''<div class="card" style="padding:12px 18px"><div class="lab">The gap our ads use</div><ul style="font-size:13.5px"><li>Competitors sell approval badges (NBHWC, ICF, NCCA), grants and discounts. None leads with a longevity specialty</li><li>Our ad leads with the specialty: "Add a Longevity Specialty", "Specialize in Longevity"</li><li>Instructor-led and a supervised practicum, against "online at your own pace"</li><li>Issued through Bar-Ilan Akadima and Health 360, in partnership with eTeacher</li><li>No income claims, no discounts, no accreditation claims</li></ul></div>'''
    return page('08 · Competitor ad messaging · verbatim',f'''<h1 style="font-size:30px;margin:8px 0 2px">What competitors say in their ads, <span class="a">and what they leave open.</span></h1>
<div class="grid" style="grid-template-columns:2.1fr 1fr;margin-top:8px"><div class="grid" style="grid-template-columns:1fr 1fr;gap:10px">{cards}</div>{gap}</div>''','Semrush Advertising Research, ad copies, US desktop, 9 Dec 2026. "..." = cut off in Semrush. Some ads show no description.')
def S_structure():
    rows=''.join(f'<tr><td><b style="color:#1a1aff">{g["n"]}</b></td><td>{g["name"]}</td><td class="m">"{g["lead"]}"</td><td>{len(g["kws"])}</td><td><b>{f0(g["vol"])}</b></td><td>{money(g["wcpc"])}</td></tr>' for g in groups)
    return page('10 · Campaign structure',f'''<h1 style="font-size:34px">10 ad groups, built from <span class="a">real US demand.</span></h1>
<div class="card" style="padding:8px 18px;margin-top:8px"><table style="font-size:13.5px"><tr><th>#</th><th>Ad group</th><th>Lead keyword</th><th>Keywords</th><th>US vol / mo</th><th>Weighted CPC*</th></tr>{rows}
<tr><td></td><td><b>Total</b></td><td></td><td>{sum(len(g["kws"]) for g in groups)}</td><td><b>{f0(TV)}</b></td><td><b>{money(WCPC)}</b></td></tr></table></div>
<div class="sub" style="font-size:12.5px;margin-top:6px">*ESTIMATE: weighted CPC = Σ(volume × CPC) ÷ Σ volume of keywords with a CPC. n/a* = Semrush shows no CPC for that term. Phrase match, US only, English, Search network only.</div>''',PULL)
def S_budget():
    sc=[('Test',3000),('Learn',6000),('Scale',10000)]; cards=''
    for n,b in sc:
        cl=b/WCPC
        cards+=f'''<div class="card" {'style="outline:3px solid #1a1aff"' if b==6000 else ''}><div class="lab">{n}{' · recommended' if b==6000 else ''}</div><div class="big">${b:,} / mo</div>
<div style="font-size:15px;margin-top:8px">Clicks / mo <b>≈ {f0(cl)}</b> <span style="color:#b26b00">ESTIMATE</span></div><div style="font-size:12.5px;color:#7a818d">${b:,} ÷ {money(WCPC)} weighted CPC</div>
<div style="font-size:15px;margin-top:6px">{cl/TV*100:.1f}% of {f0(TV)} monthly searches</div>
<div style="font-size:15px;margin-top:6px">Applications at 3–6%: <b>{f0(cl*.03)}–{f0(cl*.06)}</b> <span style="color:#b26b00">ESTIMATE</span></div></div>'''
    FL=150; sh={g['n']:6000*g['value']/TVAL for g in groups}; low=[n for n in sh if sh[n]<FL]; hiv=sum(g['value'] for g in groups if g['n'] not in low)
    A={n:(FL if n in low else (6000-FL*len(low))*GR[n]['value']/hiv) for n in sh}
    alloc=''.join(f'<span class="pill">{g["n"]} {g["name"]}: ${A[g["n"]]:,.0f}</span>' for g in groups)
    return page('11 · Budget scenarios',f'''<h1 style="font-size:36px">Budget scenarios from <span class="a">real Semrush CPCs.</span></h1>
<div class="grid" style="grid-template-columns:1fr 1fr 1fr;margin-top:12px">{cards}</div>
<div class="card" style="margin-top:12px;padding:12px 20px"><div class="lab">$6,000 split: $150 floor for small groups, rest by share of Σ(volume × CPC) · ESTIMATE</div><div style="margin-top:4px">{alloc}</div>
<div class="sub" style="font-size:12.5px;margin-top:6px">The 3–6% click-to-application rate is an ASSUMPTION, not data. Replace it with real rates after 30 days. Real CPCs vary with bids and Quality Score. Why $6k: about 1,025 clicks a month (ESTIMATE), enough to read results in the top groups within 30 days. $3k spreads too thin across 10 groups, and $10k is premature before conversion data exists.</div></div>''',PULL)
def S_neg():
    neg=['nbhwc','board certified','national board','accredited','free','cheap','salary','jobs','holistic','functional medicine','integrative nutrition','mental health coach','life coach','lifestyle medicine','longevity medicine','doctors','supplement','near me','pet']
    return page('12 · Exclusions and negatives',f'''<h1 style="font-size:36px">What we <span class="a">don't buy, and why.</span></h1>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:14px">
<div class="card"><div class="lab">Excluded demand (real US volume)</div><ul style="font-size:15px"><li>"nbhwc" {f0(bulk["nbhwc"]["vol"])}/mo and "board certified" searches: not what this program offers</li><li>"lifestyle medicine certification" {f0(bulk["lifestyle medicine certification"]["vol"])}/mo at {money(bulk["lifestyle medicine certification"]["cpc"])}: a clinical qualification, and this program is non-clinical</li><li>"accredited …" terms: not what this program offers</li><li>Brand-name searches for other schools (IIN {f0(bulk["iin health coach"]["vol"])}, Wellcoaches {f0(bulk["wellcoaches"]["vol"])}): phase 2, after a legal check</li><li>Free, cheap, salary and jobs searches: not buyers</li></ul></div>
<div class="card"><div class="lab">Negative keyword list</div><div style="margin-top:8px">{''.join(f'<span class="pill">{x}</span>' for x in neg)}</div></div></div>''',PULL)
def S_market():
    items=[('$3.14B → $5.56B','US digital health coaching, 2024 → 2030, 10.3% CAGR','Grand View Horizon'),('$7.47B → $10.76B','US health coaching, 2023 → 2029','Arizton / ResearchAndMarkets'),('$7.5T','Global wellness economy 2025, +8.9% vs 2024; $10.9T by 2030','Global Wellness Institute, Nov 2026'),('Up to 60%','of consumers call healthy aging a top or very important priority (incl. US)','McKinsey Future of Wellness 2025'),('$100 / hr','Median private-practice session rate of board-certified coaches','NBHWC 2025 survey'),('138+','NBHWC-approved training programs','lifecoachingcertification.net, Feb 2026')]
    c=''.join(f'<div class="card"><div class="big" style="font-size:32px">{a}</div><div style="font-size:15px;margin:6px 0">{b}</div><div class="lab" style="font-size:10.5px">{s}</div></div>' for a,b,s in items)
    return page('13 · Category research · market signals',f'<h1 style="font-size:36px">A growing category, <span class="a">crowded with generalists.</span></h1><div class="grid" style="grid-template-columns:repeat(3,1fr);margin-top:12px">{c}</div>','Market-size reports use different scopes. Context only, not the basis for the budget. URLs on the sources slide.')
def card(p):
    short=re.sub(r'https?://(www\.)?','',p['url'])[:60]
    return f'''<div class="pc"><div class="t">{H.escape(p["program"])}</div><div class="i">{H.escape(p["issuer"])}</div>
<div class="r"><b>Price</b><span class="p">{H.escape(p["price_usd"])}</span></div><div class="r"><b>Length</b>{H.escape(p["length"] if len(p["length"])<120 else p["length"][:118]+"…")}</div><div class="r"><b>Format</b>{H.escape(p["format"])}</div>
<div class="r"><b>Outcome</b>{H.escape((lambda t: t if len(t)<130 else t[:128]+"…")(p["credential"]+" · "+p["accreditation"]))}</div><div class="r"><b>Promise</b>{H.escape(p["promise"] if len(p["promise"])<100 else p["promise"][:98]+"…")}</div><div class="u">{short}</div></div>'''
def S_cards(chunk,i,tot):
    return page(f'13 · Category research · competitor programs ({i}/{tot})',f'<h1 style="font-size:30px;margin:8px 0 0">{H.escape(chunk[0]["cluster"]) if len({c["cluster"] for c in chunk})==1 else "Competitor programs"} <span class="a">· US market</span></h1><div class="cards">{"".join(card(p) for p in chunk)}</div>','Prices are the published list or current offer, checked 10 Dec 2026. Full fields and URLs: competitors.json')
def S_bands():
    b=[('Under $600','Spencer $579 · NESTA $579 · Efficient Coach $87 · PN Level 1 $549 · PN SSR $399','Self-paced, about 20–60 hours. Longevity-branded programs here sell biohacking.'),('$1,000–$3,400','Stanford $1,000 · ACE $995 sale · HMS $2,400 · AFPA Master $2,848 · Wellcoaches $3,395','Short university courses, or NBHWC-route schools at the entry price'),('$4,500–$8,000','Mayo $4,900 · Primal $4,495+ · Duke $5,500 · HLI $5,500 · IIN $6,595 · FMCA $7,999','Live cohorts, academic-medical names, practicums')]
    c=''.join(f'<div class="card"><div class="big" style="font-size:30px">{a}</div><div style="font-size:14.5px;margin:8px 0;line-height:1.45">{x}</div><div class="sub" style="font-size:13.5px">{y}</div></div>' for a,x,y in b)
    return page('14 · Category research · price bands',f'<h1 style="font-size:36px">Three price bands. <span class="a">Live, credentialed training sits at the top.</span></h1><div class="grid" style="grid-template-columns:repeat(3,1fr);margin-top:14px">{c}</div><div class="sub" style="font-size:14px;margin-top:14px">No price is shown for our program. Pricing is a business decision outside this deck.</div>','Sources: competitors.json (program pages, checked 10 Dec 2026)')
def S_gaps():
    gp=[('University issuer plus a longevity specialty','Duke and Mayo teach general coaching. Stanford and HMS are short courses with no coach credential. Harvard Chan longevity is still in development.'),('Instructor-led, not self-paced','Every longevity-branded certificate under $600 is self-paced. Live cohorts (Wellcoaches, Duke) sell at $3,395–$5,500.'),('Evidence, not biohacking','Spencer and NESTA sell sauna, cold and biohacking. HLI sells revenue and referrals. Our six courses are evidence-led.'),('Non-clinical, for licensed professionals','A4M and ACLM require clinical degrees. 8% of board-certified coaches are nurses, 6% nutrition professionals, 54% have a master\'s.'),('Purpose and social connection','Only Wholebeing and HMS cover them. Two of our six courses do.'),('A specialty to stand out','45% of board-certified coaches are unhappy with pay. A specialty credential differentiates a practice. No income claims in ads.')]
    c=''.join(f'<div class="card"><div style="font-weight:800;font-size:17px;color:#1a1aff">{i+1}. {a}</div><div style="font-size:14px;margin-top:6px;line-height:1.45">{b}</div></div>' for i,(a,b) in enumerate(gp))
    return page('15 · Positioning gaps',f'<h1 style="font-size:36px">Where this certificate <span class="a">wins.</span></h1><div class="grid" style="grid-template-columns:repeat(3,1fr);margin-top:12px">{c}</div><div class="sub" style="font-size:13px;margin-top:10px">Threats: NBHWC approval is required by 24% of employers, and we don\'t claim it. Harvard Chan is building longevity courses. Precision Nutrition sets a sub-$600 reference price.</div>','Sources: competitors.json · NBHWC 2025 survey')
def S_sources():
    s=['Semrush US database: Keyword Overview, Keyword Magic Tool, Domain Overview, pulled 10 Dec 2026 11:06–11:13 Israel time (/semrush_pull)','bls.gov/ooh: registered-nurses, dietitians-and-nutritionists, fitness-trainers-and-instructors, health-educators (2025 data)','nbhwc.org/wp-content/uploads/2026/01/NBHWC-Annual-Survey-Report-2025.pdf','grandviewresearch.com/horizon/outlook/digital-health-coaching-market/united-states','researchandmarkets.com/report/united-states-health-coach-market','globalwellnessinstitute.org/industry-research/2026-global-wellness-economy-monitor/','mckinsey.com/industries/consumer-packaged-goods/our-insights/future-of-wellness-trends-2025','lifecoachingcertification.net/certifications/nbhwc/ (138+ approved programs)','Competitor prices: program pages listed in competitors.json (22 programs)','Semrush Advertising Research (US desktop, data date 9 Dec 2026): estimated monthly Google Ads spend and ad copies, /semrush_pull/ads/*.csv']
    return page('Sources and next steps',f'''<div class="grid" style="grid-template-columns:1.3fr 1fr;margin-top:16px"><div class="card"><div class="lab">Sources</div><ul style="font-size:13.5px">{"".join(f"<li>{x}</li>" for x in s)}</ul></div>
<div class="card"><div class="lab">Before launch</div><ul style="font-size:14.5px"><li>Real landing page URL. The display URL is a placeholder</li><li>Bar-Ilan and eTeacher sign-off on the name, issuer line and designation</li><li>Re-check CPCs in Keyword Planner once a Google Ads account exists</li><li>Replace the 3–6% assumption with real rates after 30 days</li></ul></div></div>
<div class="sub" style="font-size:13px;margin-top:14px">Ads: headlines ≤ 30 characters, descriptions ≤ 90. No price, dates, accreditation or health promises. The designation is proposed and subject to final institutional approval. Search results shown under the ads are illustrative.</div>''')

import csv as _csv, glob as _glob
# ---- display names for ad groups (search themes, not product claims)
_NM={'01':('Health Coach Searches',['Health Coach','Searches']),'02':('Certified Health Coach Searches',['Certified Health','Coach Searches']),'03':('Wellness Coach Searches',['Wellness Coach','Searches']),'04':('Health and Wellness Coach Searches',['Health and Wellness','Coach Searches']),'05':('Nutrition Coach Searches',['Nutrition Coach','Searches']),'06':('Health Coach Training Searches',['Health Coach','Training Searches']),'07':('Nurse Coach Searches',['Nurse Coach','Searches']),'08':('Longevity Coach Searches',['Longevity Coach','Searches']),'09':('Sleep Coach Searches',['Sleep Coach','Searches']),'10':('Online Health Coach Searches',['Online Health','Coach Searches'])}
for g in groups: g['name'],g['nl']=_NM[g['n']]
GR={g['n']:g for g in groups}
comps_all=json.load(open('/workspace/gdeck/research/competitors.json'))['programs']
DIRECT=[p for p in comps_all if p.get('tier')=='direct']
SRC10='Semrush US, 10 Dec 2026'
# ---- advertisers on exact terms
SH={'integrativenutrition.com':'IIN','precisionnutrition.com':'Precision Nutrition','wellcoachesschool.com':'Wellcoaches','acefitness.org':'ACE','healthcoachinstitute.com':'Health Coach Institute','functionalmedicinecoaching.org':'FMCA','mindbodygreen.com':'mindbodygreen','lifestylemedicine.org':'ACLM'}
ADV={}
for f in _glob.glob('/workspace/semrush_pull/ads/*_keywords.csv'):
    dom=f.split('/')[-1].replace('_keywords.csv','')
    for r in _csv.DictReader(open(f)):
        ADV.setdefault(r['keyword'].strip().lower(),{}).setdefault(SH.get(dom,dom),set()).add(int(r['position']))
def advs(k):
    a=ADV.get(k)
    if not a: return ''
    return ', '.join(f'{n} (pos {"/".join(str(x) for x in sorted(p))})' for n,p in a.items())
def S_direct():
    A=[p for p in DIRECT if p['direct_group'].startswith('University')]; B=[p for p in DIRECT if p['direct_group'].startswith('Longevity')]
    def col(title,L):
        rows=''.join(f'<div style="padding:7px 0;border-top:1px solid #f0f1f4"><div style="font-weight:800;font-size:14.5px">{H.escape(p["program"].split(";")[0])}</div><div style="font-size:12.5px;color:#5b6474">{H.escape(p["issuer"])}</div><div style="font-size:12.5px;margin-top:2px"><b style="color:#1a1aff">{H.escape(p["price_usd"].split(" (")[0])}</b> · {H.escape(p["format"])}</div></div>' for p in L)
        return f'<div class="card" style="padding:14px 20px"><div class="lab">{title}</div>{rows}</div>'
    bd=[('spencer institute longevity coach certification',90,4.14),('longevity course harvard',30,4.40),('harvard longevity course',30,None),('stanford longevity course',10,None)]
    pills=''.join(f'<span class="pill">{k} · {v} · {money(c) if c else "no CPC"}</span>' for k,v,c in bd)
    return page('06 · Direct competitors',f'''<h1 style="font-size:34px">Our direct competitors: <span class="a">medical-center programs and longevity-branded certifications.</span></h1>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:10px">{col('University and medical-center programs',A)}{col('Longevity-branded certifications',B)}</div>
<div class="card" style="margin-top:12px;padding:10px 20px"><div class="lab">Searches for these competitors by name (US volume · CPC)</div><div style="margin-top:4px">{pills}</div><div class="sub" style="font-size:12.5px;margin-top:6px">spencerinstitute.com: 572 organic US visits a month, 0 paid keywords (Semrush Domain Overview). Harvard T.H. Chan longevity courses are in development. Prices and formats: competitors.json.</div></div>''',SRC10)
def _row(r,adv=True):
    a=advs(r['k']) if adv else ''
    return f'<div style="display:flex;align-items:baseline;gap:12px;padding:6px 0;border-top:1px solid #f0f1f4;font-size:15px"><div style="width:350px;font-family:Menlo,monospace;font-size:14.5px;color:#1a1aff">{r["k"]}</div><div style="width:70px;text-align:right;font-weight:800">{f0(r["vol"])}</div><div style="width:80px;text-align:right;font-weight:800">{money(r["cpc"])}</div><div style="width:50px;text-align:right;color:#7a818d">{"" if r["kd"] is None else str(int(r["kd"]))+"%"}</div><div style="font-size:13px;color:#b26b00;flex:1">{a or '<span style="color:#b8bdc7">none listed</span>'}</div></div>'
HDR='<div style="display:flex;gap:12px;font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:#7a818d;font-weight:600;padding-bottom:4px"><div style="width:350px">Search term</div><div style="width:70px;text-align:right">Vol / mo</div><div style="width:80px;text-align:right">CPC</div><div style="width:50px;text-align:right">KD</div><div style="flex:1">Other advertisers on this exact term</div></div>'
_allk=sorted([r for g in groups for r in g['kws']],key=lambda r:(-r['vol'],r['k']))
TOP15=_allk[:15]
_extra=[r for r in _allk if r['k']=='how to become a certified health coach']
def S_cpc1():
    rows=''.join(_row(r) for r in TOP15+[e for e in _extra if e not in TOP15])
    return page('07 · Cost per click, per search term (1/2)',f'''<h1 style="font-size:32px;margin:8px 0 6px">Cost per click, per search term: <span class="a">top 15 by volume.</span></h1>
<div class="card" style="padding:12px 22px">{HDR}{rows}</div><div class="sub" style="font-size:12px;margin-top:6px">CPC = Semrush US average CPC. n/a* = Semrush shows no CPC for the term. Advertisers: where Semrush Advertising Research lists another advertiser on that exact term (US desktop, 9 Dec 2026). "None listed" = no advertiser shown in Semrush, not proof that none bid.</div>''',SRC10)
def S_cpc2():
    g=GR['08']; ks=g['kws']; h=(len(ks)+1)//2
    def col(L): return '<div class="card" style="padding:10px 18px">'+''.join(f'<div style="display:flex;gap:10px;padding:5px 0;border-top:1px solid #f0f1f4"><div style="flex:1;font-family:Menlo,monospace;font-size:13px;color:#1a1aff">{r["k"]}</div><div style="width:60px;text-align:right;font-weight:800">{f0(r["vol"])}</div><div style="width:70px;text-align:right;font-weight:800">{money(r["cpc"])}</div></div>' for r in L)+'</div>'
    return page('08 · Cost per click, per search term (2/2)',f'''<h1 style="font-size:32px;margin:8px 0 6px">Cost per click: <span class="a">the longevity terms.</span></h1>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:6px">{col(ks[:h])}{col(ks[h:])}</div>
<div class="sub" style="font-size:13px;margin-top:8px">All {len(ks)} longevity-coach terms: {f0(g["vol"])} US searches a month, weighted average CPC {money(g["wcpc"])} (ESTIMATE = Σ(volume × CPC) ÷ Σ volume of terms with a CPC). Semrush shows no advertisers on any of these exact terms. Columns: term, US volume a month, CPC.</div>''',SRC10)
def S_admsg():
    q=[('IIN','"NBHWC-Approved Program - Become A Wellness Coach"','"Receive a comprehensive holistic health education. Flexible, expert-led, designed for ROI. Build a business you believe in with support at every step. HSA & FSA Eligible. Grants Available."','Approval badge, grants, HSA/FSA'),
       ('IIN','"Integrative Nutrition® - Integrative Nutrition Course"','"… an accredited coaching certification. Become a certified health coach & help others live healthier, happier lives. Grants Available. Classes Start Nov 16th."','Accreditation, grants, start date'),
       ('Health Coach Institute','"Health Coach Institute - Be Certified in Just 6 Months"','"CCE Accredited by the International Coach Federation (ICF). 100% Online. Get Info!"','Accreditation, speed'),
       ('Health Coach Institute','"Become a Life Coach"','"… Get Certified As a Health & Life Coach… Earn $100–$150 Per Hour."','Income claim'),
       ('ACE','"Register for your exam - Resources and tips"','"Earn a respected credential with the NCCA-accredited ACE Certification exam."','Accreditation'),
       ('ACE','"Group Fitness Certification Online , Black Friday Savings , 50%..."','"Every ACE Pro Is Part of Something Bigger—Join Them Today. ACE Is a Nonprofit That Funds..."','Discount, community'),
       ('Precision Nutrition','"Precision Nutrition Certification - Online at your own pace"','(no description shown)','Self-paced'),
       ('Wellcoaches','"Health and Wellness Coach National Certification - Health..."','(no description shown)','National certification')]
    cards=''.join(f'<div class="pc" style="height:auto;padding:10px 14px;font-size:12px"><div style="display:flex;justify-content:space-between"><span class="lab" style="font-size:10px">{a}</span><span class="pill" style="margin:0;font-size:10.5px">{d}</span></div><div style="font-weight:700;color:#1a0dab;margin:4px 0">{H.escape(b)}</div><div style="color:#4d5156">{H.escape(c)}</div></div>' for a,b,c,d in q)
    gap='<div class="card" style="padding:12px 18px"><div class="lab">What this means for our ads</div><ul style="font-size:13.5px"><li>These are other advertisers on our search terms, not our direct competitors</li><li>Their ads sell approval badges, grants, discounts, speed and income. None of the 8 shown mentions longevity</li><li>Our ads lead with the longevity specialty: "Add a Longevity Specialty", "Specialize in Longevity"</li><li>Instructor-led with a supervised practicum, against "online at your own pace"</li><li>Issuer line: Issued through Bar-Ilan Akadima and Health 360, in partnership with eTeacher</li><li>We make no income, discount, approval or recognition claims</li></ul></div>'
    return page('09 · Ads currently running on our search terms',f'''<h1 style="font-size:30px;margin:8px 0 2px">Ads currently running on our search terms. <span class="a">Verbatim, other advertisers.</span></h1>
<div class="grid" style="grid-template-columns:2.1fr 1fr;margin-top:8px"><div class="grid" style="grid-template-columns:1fr 1fr;gap:10px">{cards}</div>{gap}</div>''','Semrush Advertising Research, ad copies, US desktop, 9 Dec 2026. "..." = cut off in Semrush. Some ads show no description. Quotes are the advertisers\' own words.')
def S_cards(chunk,i,tot):
    pass
def S_dcards(L,title,n):
    return page(f'{n} · Direct competitors · {title}',f'<h1 style="font-size:30px;margin:8px 0 0">{title} <span class="a">· US market</span></h1><div class="cards">{"".join(card(p) for p in L)}</div>','Prices are the published list or current offer, checked 10 Dec 2026. Full fields and URLs: competitors.json')
def S_bands():
    b=[('Under $600','Spencer $579 · NESTA $579 · Efficient Coach $87','Self-paced longevity-branded certifications, about 20–60 hours. Content leans on biohacking.'),('$1,000–$2,400','Stanford Foundations of Longevity $1,000 · Harvard Medical School $2,400','Short online courses from university brands'),('$4,900–$5,500','Mayo $4,900 · Duke $5,500 · Human Longevity Institute $5,500','Cohort and practitioner programs')]
    c=''.join(f'<div class="card"><div class="big" style="font-size:30px">{a}</div><div style="font-size:14.5px;margin:8px 0;line-height:1.45">{x}</div><div class="sub" style="font-size:13.5px">{y}</div></div>' for a,x,y in b)
    return page('Category research · price bands (direct competitors)',f'<h1 style="font-size:34px">Three price bands. <span class="a">Live, instructor-led programs sit at the top.</span></h1><div class="grid" style="grid-template-columns:repeat(3,1fr);margin-top:14px">{c}</div><div class="sub" style="font-size:14px;margin-top:14px">Harvard T.H. Chan (in development) and A4M (clinician fellowship) have no published price. No price is shown for our program. Wider coach-training schools are in competitors.json as context, not as direct competitors.</div>','Sources: competitors.json (program pages, checked 10 Dec 2026)')
def S_gaps():
    gp=[('Bar-Ilan Akadima and Health 360 issuer, plus a longevity specialty','Duke and Mayo teach general coaching. Stanford and Harvard Medical School offer short courses. Harvard T.H. Chan longevity is still in development.'),('Instructor-led, not self-paced','Every longevity-branded certification under $600 is self-paced. Mayo and Duke run cohort programs at $4,900–$5,500.'),('Evidence, not biohacking','Spencer and NESTA sell sauna, cold and biohacking. HLI sells revenue and referrals. Our six courses are evidence-led.'),('Non-clinical, for licensed professionals','A4M\'s longevity fellowship targets physicians and licensed clinicians. In NBHWC\'s 2025 survey, 8% of coaches are nurses, 6% nutrition professionals, 54% hold a master\'s.'),('Purpose and social connection','Only Harvard Medical School (happiness) touches it among direct competitors. Two of our six courses cover it.'),('A specialty to stand out','45% of coaches in NBHWC\'s 2025 survey are unhappy with pay. A specialty can differentiate a practice. No income claims in ads.')]
    c=''.join(f'<div class="card"><div style="font-weight:800;font-size:16px;color:#1a1aff">{i+1}. {a}</div><div style="font-size:14px;margin-top:6px;line-height:1.45">{b}</div></div>' for i,(a,b) in enumerate(gp))
    return page('Category research · positioning gaps',f'<h1 style="font-size:36px">Where this program <span class="a">stands out.</span></h1><div class="grid" style="grid-template-columns:repeat(3,1fr);margin-top:12px">{c}</div><div class="sub" style="font-size:13px;margin-top:10px">Risks: Harvard T.H. Chan is building longevity courses. Some employers require a specific coaching credential (24% in NBHWC\'s 2025 survey); this program is non-clinical advisory training and makes no such claim. Self-paced certificates ($87–$579) set a low reference price.</div>','Sources: competitors.json · NBHWC 2025 survey')
def S_sources():
    s=['Semrush US database: Keyword Overview, Keyword Magic Tool, Domain Overview, pulled 10 Dec 2026 11:06–11:13 Israel time (/semrush_pull)','Semrush Advertising Research (US desktop, data date 9 Dec 2026): advertisers on exact terms and ad copies, /semrush_pull/ads/*.csv','bls.gov/ooh: registered-nurses, dietitians-and-nutritionists, fitness-trainers-and-instructors, health-educators (2025 data)','nbhwc.org/wp-content/uploads/2026/01/NBHWC-Annual-Survey-Report-2025.pdf','grandviewresearch.com/horizon/outlook/digital-health-coaching-market/united-states','researchandmarkets.com/report/united-states-health-coach-market','globalwellnessinstitute.org/industry-research/2026-global-wellness-economy-monitor/','mckinsey.com/industries/consumer-packaged-goods/our-insights/future-of-wellness-trends-2025','lifecoachingcertification.net/certifications/nbhwc/ (138+ approved programs)','Competitor program details: program pages listed in competitors.json (10 direct competitors, 12 other programs)']
    return page('Sources and next steps',f'''<div class="grid" style="grid-template-columns:1.3fr 1fr;margin-top:16px"><div class="card"><div class="lab">Sources</div><ul style="font-size:13px">{"".join(f"<li>{x}</li>" for x in s)}</ul></div>
<div class="card"><div class="lab">Before launch</div><ul style="font-size:14.5px"><li>Real landing page URL. The display URL is a placeholder</li><li>Bar-Ilan and eTeacher sign-off on the name, issuer line and designation</li><li>Re-check CPCs in Keyword Planner once a Google Ads account exists</li><li>Replace the 3–6% assumption with real rates after 30 days</li></ul></div></div>
<div class="sub" style="font-size:13px;margin-top:14px">Ads: headlines ≤ 30 characters, descriptions ≤ 90. Only the approved program name, issuer line and proposed designation are used. No price, dates or health promises. The designation is proposed and subject to final institutional approval. Search results shown under the ads are illustrative.</div>''')
exec(open('area2.py').read())
TPL='file:///workspace/gdeck/src/slide-builder/template.html'
OUT='/workspace/gdeck-twoarea/out1'; os.makedirs(OUT,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); ctx=b.new_context(viewport=dict(width=1440,height=810),device_scale_factor=2); pg=ctx.new_page()
    pg.goto(TPL); pg.add_style_tag(content='.stats{visibility:hidden}')
    ads=[]
    for g in G:
        for mode in ['desktop','mobile']:
            open(f'/tmp/g3audit/ad_{g["n"]}_{mode}.json','w').write(json.dumps(ad(g,mode))) if (os.makedirs('/tmp/g3audit',exist_ok=True) or True) else 0
            pg.evaluate('d=>{window.__SLIDE__=d;window.__renderSlide();}',ad(g,mode)); pg.wait_for_timeout(80)
            if mode=='mobile':
                pg.evaluate('h=>{const m=document.querySelector(".meta-panel");m.insertAdjacentHTML("beforeend",h)}',mobile_meta_extra(g))
            f=f'/tmp/g3_ad_{g["n"]}_{mode}.png'; pg.screenshot(path=f,clip=dict(x=0,y=0,width=1440,height=810)); ads.append(f)
    chunks=[comps[i:i+6] for i in range(0,len(comps),6)]
    DA=[p for p in DIRECT if p['direct_group'].startswith('University')]; DB=[p for p in DIRECT if p['direct_group'].startswith('Longevity')]
    strat=[S_title('file:///tmp/g3_ad_01_desktop.png'),S_insight(),S_two(),S_data(),S_audience(),S_universe(),S_longevity(),S_direct(),S_cpc1(),S_cpc2(),S_admsg(),S_structure(),S_budget(),S_neg(),S_market(),S_dcards(DA,'University and medical-center programs','Category research'),S_dcards(DB,'Longevity-branded certifications','Category research'),S_bands(),S_gaps(),S_a2_demand(),S_a2_price(),S_a2_groups()]; strat=[renum(h) for h in strat]
    allp=[]
    for i,h in enumerate(strat+['ADS',S_sources()]):
        if h=='ADS': allp+=ads; continue
        os.makedirs('/tmp/g3audit',exist_ok=True); open(f'/tmp/g3audit/s_{i:02d}.html','w').write(h); open('/tmp/g3_s.html','w').write(h); pg.goto('file:///tmp/g3_s.html'); pg.wait_for_timeout(120)
        f=f'/tmp/g3_st_{i}.png'; pg.screenshot(path=f); allp.append(f)
    for f in os.listdir(OUT): os.remove(os.path.join(OUT,f))
    for i,f in enumerate(allp,1): shutil.copy(f,f'{OUT}/slide-{i:02d}.png')
    print('slides',len(allp)); b.close()
