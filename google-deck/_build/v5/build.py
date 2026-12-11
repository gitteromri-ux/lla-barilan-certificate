import os, sys, json, re, shutil, html as H
os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open('v3lib.py').read())          # v3 deck definitions (Area 2 content, unchanged)
from area1 import A1, A1_VOL, A1_VAL, A1_WCPC, A1_KW, FORBID, CLAIMS, kw as a1kw, SR, ZERO
from area2x import GX
MODE=sys.argv[1] if len(sys.argv)>1 else 'full'
AMB='#b26b00'
def fmt_vol(k):
    if k['st']=='np': return 'not pulled'
    return f0(k['vol'])
def fmt_cpc(k):
    if k['st']=='np': return 'not pulled'
    return money(k['cpc'])
def fmt_kd(k):
    return '–' if k.get('kd') is None else f"{k['kd']}%"
def tag(area,k):
    return re.sub(r'<div class="k">',f'<div class="k"><b>Area {area}</b> · ',k,count=1)
# ---------------- Area 1 ads
def ad1(g,mode):
    c=COMP[g['comp']]
    return dict(n=g['n'],name=g['name'],nameLines=g['nl'],query=g['q'],domainShown=DOM+' (placeholder)',
      headline=f"{g['h'][0]} — {g['h'][1]}",desc=f"{g['d'][0]} {g['d'][1]}",descShort=g['d'][0],
      sitelinks=[dict(t=a,d=b) for a,b in g['sl']],tabs=["All","News","Videos","Books","Forums","Images","More"],
      counts=dict(results='',secs=''),competitor=dict(zip(['name','host','heading','snippet'],c)),match=g['match'],mode=mode)
def meta1(g):
    k=a1kw(g['q'])
    grp=f"{f0(g['vol'])} measured searches · avg {money(g['wcpc'] or 0)}" if g['vol'] else ('terms not pulled yet' if g['nnp'] else 'Semrush shows 0')
    return f'''<div class="meta-row"><div class="k">US vol</div><div class="v">{fmt_vol(k)}{" / mo" if k["st"]!="np" else ""}</div></div><div class="meta-row"><div class="k">CPC</div><div class="v">{fmt_cpc(k)}</div></div><div class="meta-row"><div class="k">Group</div><div class="v">{grp}</div></div>'''
def badge1(g):
    k=a1kw(g['q'])
    if k['st']=='np': return 'Semrush US · lead term not pulled yet'
    return f"Semrush US · {f0(k['vol'])} / mo · CPC {money(k['cpc'])}"
# ---------------- Area 2 expansion ads (same structure as v3 ad())
def ad2x(g,mode):
    sl=[(g['h'][1],g['d'][2]),(g['h'][2],g['d'][3]),(g['h'][3],"Six courses. Supervised practicum and capstone."),(g['h'][4],"Admission for relevant professionals. Apply now.")]
    c=COMP[g['comp']]
    return dict(n=g['n'],name=g['name'],nameLines=g['nl'],query=g['q'],domainShown=DOM+' (placeholder)',
      headline=f"{g['h'][0]} — {g['h'][1]}",desc=f"{g['d'][0]} {g['d'][1]}",descShort=g['d'][0],
      sitelinks=[dict(t=a,d=b) for a,b in sl],tabs=["All","News","Videos","Books","Forums","Images","More"],
      counts=dict(results='',secs=''),competitor=dict(zip(['name','host','heading','snippet'],c)),match='Phrase',mode=mode)
def meta2x(g):
    r=[x for x in g['kws'] if x['k']==g['q']][0]
    return f'''<div class="meta-row"><div class="k">US vol</div><div class="v">{f0(r["vol"])} / mo</div></div><div class="meta-row"><div class="k">CPC</div><div class="v">{money(r["cpc"])}</div></div><div class="meta-row"><div class="k">Group</div><div class="v">{f0(g["vol"])} searches · avg {money(g["wcpc"])}</div></div>'''
def badge2(gq_vol,gq_cpc): return f"Semrush US · {f0(gq_vol)} / mo · CPC {money(gq_cpc)}"
def badge_v3(g):
    gr=GR[g['n']]; k=[r for r in gr['kws'] if r['k']==g['q']]; r=k[0] if k else gr['kws'][0]
    return badge2(r['vol'],r['cpc'])
# ---------------- new slides
A1M=[g for g in A1 if g['vol']]; NPN=sum(1 for k in A1_KW if k['st']=='np'); ZN=sum(1 for k in A1_KW if k['st']=='z'); MN=sum(1 for k in A1_KW if k['st']=='m')
A2_GROUPS=19; A2_KW=sum(len(g['kws']) for g in groups)
def S_cover(img):
    return f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div style="position:absolute;left:64px;top:120px;width:640px"><div class="k">Google Ads · Search campaign strategy · US</div>
<h1 style="font-size:42px">Professional Certificate in Longevity and Lifelong Wellbeing Advisory Practice<br><span class="a">search strategy and ad previews.</span></h1>
<div class="sub" style="font-size:17px">Two strategic areas on one plan: <b>1.</b> the longevity instructor and biohacking certification market, and <b>2.</b> health and wellness coach searches. Issued through Bar-Ilan Akadima and Health 360, in partnership with eTeacher, subject to final institutional approval.</div>
<div style="display:flex;gap:12px;margin-top:22px">{''.join(f'<div class="card" style="padding:12px 16px"><div class="big" style="font-size:30px">{a}</div><div class="lab" style="font-size:10.5px">{b}</div></div>' for a,b in [('2','Strategic areas'),('39','Ad groups'),('78','Ad mockups')])}</div></div>
<img src="{img}" style="position:absolute;right:40px;top:200px;width:700px;border-radius:10px">
<div class="foot" style="bottom:40px"><span><b style="color:#4285f4">G</b> Search · Sponsored</span><span>Semrush US data · 2 Strategic Areas · 39 Ad Groups · 78 Mockups · December 2026</span></div></body></html>'''
def S_overview():
    def col(n,title,stats,bul,acc):
        st=''.join(f'<div style="flex:1"><div class="big" style="font-size:30px;color:{acc}">{a}</div><div style="font-size:12px;color:#5b6474">{b}</div></div>' for a,b in stats)
        return f'''<div class="card" style="padding:18px 22px;border-top:5px solid {acc}"><div class="lab" style="color:{acc}">Strategic area {n}</div><div style="font-weight:800;font-size:23px;line-height:1.2;margin:4px 0 12px">{title}</div>
<div style="display:flex;gap:12px">{st}</div><ul style="font-size:14px;margin-top:12px;line-height:1.45">{''.join(f"<li>{x}</li>" for x in bul)}</ul></div>'''
    c1=col(1,'Longevity instructor and biohacking certification market',[('20','ad groups'),(f0(A1_VOL),'measured US searches / mo'),(money(A1_WCPC),'weighted CPC · ESTIMATE')],
      ['Core: people searching to <b>become a longevity instructor</b>, teacher, coach or certified longevity professional',
       'Biohacking used as an added synonym: biohacking instructor, certification, teaching course',
       f'{len(A1_KW)} keywords: {MN} with Semrush US volume, {ZN} that Semrush shows at 0, {NPN} not pulled yet (no number shown)',
       'Bid for the top spot on every exact-fit search; low KD (3–18%)','40 ad mockups (20 desktop, 20 iPhone)'],AMB)
    c2=col(2,'Health and wellness coach demand',[('19','ad groups'),(f0(TV),'US searches / mo'),(money(WCPC),'weighted CPC · ESTIMATE')],
      [f'The original plan, unchanged: 10 ad groups, {A2_KW} keywords, Semrush US data, $3k / $6k / $10k budget scenarios, competitor benchmarks, audience sizes',
       'Plus 9 tighter ad groups (11–19) split from the same 190-keyword universe',
       'Buy the scale of coach searches, and sell the longevity specialty in the ad',
       '38 ad mockups (the 20 original, plus 18 new)'],'#1a1aff')
    return page('Executive overview · two strategic areas',f'''<h1 style="font-size:36px;margin:8px 0 12px">One campaign plan, <span class="a">two strategic areas.</span></h1>
<div class="grid" style="grid-template-columns:1fr 1fr;gap:18px">{c1}{c2}</div>''','Semrush US database, pulled 10 Dec 2026, 11:06–11:13 Israel time. Weighted CPC ESTIMATE = Σ(volume × CPC) ÷ Σ volume of terms with a CPC. Area 1 terms not pulled: the Semrush connector returned "no API units left" on 11 Dec 2026.')
def bars(L,mx):
    return ''.join(f'<div style="display:flex;align-items:center;gap:12px;margin:11px 0"><div style="width:400px;flex:none;white-space:nowrap;font-family:Menlo,monospace;font-size:12.5px;color:{AMB}">{k["k"]}</div><div class="bar l" style="flex:none;width:{max(6,int(190*k["vol"]/mx))}px"></div><div style="font-weight:800;font-size:15px">{f0(k["vol"])}</div><div style="color:#7a818d;font-size:12px;white-space:nowrap">CPC {money(k["cpc"])} · KD {fmt_kd(k)}</div></div>' for k in L)
def S1_opp():
    top=sorted([k for k in A1_KW if k['st']=='m'],key=lambda k:-k['vol'])
    seen=set(); T=[]
    for k in top:
        if k['k'] in seen: continue
        seen.add(k['k']); T.append(k)
    T=T[:10]
    return page('01 · The opportunity',f'''<h1 style="font-size:34px;margin:8px 0 10px">Area 1: people searching to <span class="a">become a longevity instructor.</span></h1>
<div class="grid" style="grid-template-columns:1.45fr 1fr;gap:16px"><div class="card" style="padding:14px 20px"><div class="lab">Top measured terms · US searches a month</div>{bars(T,140)}</div>
<div class="card" style="padding:14px 20px"><div class="lab">What it means</div><ul style="font-size:14.5px;line-height:1.5"><li>Exact-fit demand is small but cheap and unclaimed: {f0(A1_VOL)} measured searches a month at a {money(A1_WCPC)} weighted CPC (ESTIMATE), KD 3–18%</li><li>The ads sell one thing: <b>a professional pathway to teach and advise on longevity</b>, live and instructor-led</li><li>Self-paced sellers ($87–$579) own these terms organically; we take the top paid slot</li><li>Instructor, teacher, biohacking and anti-aging terms: {NPN} keywords still to pull from Semrush before launch</li></ul></div></div>''','Semrush US, Keyword Magic Tool and Keyword Overview, pulled 10 Dec 2026 11:06–11:13 Israel time (kmt_longevity_certification, kmt_longevity_coach, kmt_longevity_coach_certification, kmt_longevity_course, keyword_overview_bulk). KD "–" = Semrush shows n/a.')
def S1_demand():
    M=sorted({k['k']:k for k in A1_KW if k['st']=='m'}.values(),key=lambda k:-k['vol'])
    rows=''.join(f'<tr><td class="m" style="padding:2px 8px">{k["k"]}</td><td style="padding:2px 8px"><b>{f0(k["vol"])}</b></td><td style="padding:2px 8px">{money(k["cpc"])}</td><td style="padding:2px 8px">{fmt_kd(k)}</td></tr>' for k in M)
    Z=sorted({k['k'] for k in A1_KW if k['st']=='z'})
    NP=sorted({k['k'] for k in A1_KW if k['st']=='np'})
    pend=''.join(f'<span class="pill" style="background:#fff3df;color:#8a5300;font-size:11px;padding:3px 8px;margin:2px">{k}</span>' for k in NP)
    return page('02 · Demand · Semrush US',f'''<h1 style="font-size:28px;margin:4px 0 8px">Every Area 1 keyword, <span class="a">as Semrush US reports it.</span></h1>
<div class="grid" style="grid-template-columns:1.05fr 1fr;gap:14px"><div class="card" style="padding:6px 16px"><table style="font-size:11.5px"><tr><th>Keyword ({len(M)} with volume)</th><th>US vol / mo</th><th>CPC</th><th>KD</th></tr>{rows}</table></div>
<div><div class="card" style="padding:10px 16px"><div class="lab">Semrush shows 0 US searches ({len(Z)})</div><div style="font-size:11.5px;margin-top:4px;line-height:1.45">{", ".join(Z)}</div></div>
<div class="card warn" style="padding:10px 16px;margin-top:10px"><div class="lab">Not pulled yet · no number shown ({len(NP)})</div><div style="margin-top:4px">{pend}</div><div class="sub" style="font-size:11px;margin-top:4px">The Semrush connector returned "no API units left" on 11 Dec 2026, so these terms show "not pulled". Nothing is estimated. Pull them before launch.</div></div></div></div>''','Semrush US, pulled 10 Dec 2026 11:06–11:13 Israel time. Zero-volume terms from the Keyword Magic Tool "0 volume" lists (raw/b1.txt) and the bulk Keyword Overview. CPC n/a* = Semrush shows no CPC.')
def S1_price():
    bands=[('$87–$579','Self-paced certificates','Efficient Coach $87 · Spencer Institute $579 · NESTA $579','About 20–60 hours of self-paced video. Content leans on biohacking.',['Live online lessons with an instructor, not self-paced video','A pathway to teach and advise, with a supervised practicum','Bid: top slot on "longevity coach certification" ($4.32) and "longevity certification" ($4.69)']),
           ('$1,000–$2,400','Short university courses','Stanford Online $1,000 · Harvard Medical School $2,400','Short online overview courses. No instructor pathway, no practicum.',['A full professional pathway, not a single short course','30 live online lessons of 90 minutes','Bid: brand course terms only in phase 2, e.g. "longevity course harvard" ($4.40)']),
           ('$4,900–$5,500','Live cohorts','Mayo Clinic $4,900 · Duke $5,500 · Human Longevity Institute $5,500','Cohort and practitioner programs, mostly general coaching.',['A longevity specialty you can teach, not general coaching','Live online, one 90-minute lesson a week','Bid: "longevity courses online" ($4.12) and instructor terms after the pull'])]
    c=''.join(f'<div class="card" style="padding:14px 18px"><div style="font-weight:800;font-size:24px;color:#1a1aff">{a}</div><div class="lab" style="margin-top:2px">{t}</div><div style="font-size:13px;margin-top:6px">{b}</div><div style="font-size:12px;color:#5b6474;margin-top:4px">{d}</div><div class="lab" style="margin-top:10px;color:{AMB}">How we compete and bid</div><ul style="font-size:13px;margin-top:2px">{"".join(f"<li>{x}</li>" for x in L)}</ul></div>' for a,t,b,d,L in bands)
    return page('03 · Competitive price position',f'''<h1 style="font-size:30px;margin:6px 0 10px">Three competitor tiers. <span class="a">We sell the instructor pathway none of them offer.</span></h1>
<div class="grid" style="grid-template-columns:repeat(3,1fr);gap:12px">{c}</div>
<div class="card" style="margin-top:10px;padding:10px 18px"><div class="lab">Our program, as stated on the site</div><div style="font-size:13.5px;margin-top:3px">Six courses, 30 live online lessons of 90 minutes, a supervised practicum and a capstone. No price is shown in this deck or in the ads. Ads make no income, discount, approval or recognition claims and do not name competitors.</div></div>''','Competitor prices: published list or current offer, checked 10 Dec 2026 (competitors.json). CPCs: Semrush US, 10 Dec 2026. Issuer line: Issued through Bar-Ilan Akadima and Health 360, in partnership with eTeacher, subject to final institutional approval.')
FLOOR=150
def a1_alloc(g):
    if g['n']=='L20': return 0
    return max(FLOOR,round(g['value']))
A1_BUD=sum(a1_alloc(g) for g in A1)
def S1_groups():
    def st(g):
        p=[]
        if g['nm']: p.append(f"{g['nm']} measured")
        if g['nz']: p.append(f"{g['nz']} at 0")
        if g['nnp']: p.append(f"<span style='color:{AMB}'>{g['nnp']} not pulled</span>")
        return ' · '.join(p)
    rows=''.join(f'<tr><td style="padding:2px 6px"><b style="color:{AMB}">{g["n"]}</b></td><td style="padding:2px 6px">{g["name"]}</td><td class="m" style="padding:2px 6px">"{g["q"]}"</td><td style="padding:2px 6px">{len(g["kws"])}</td><td style="padding:2px 6px"><b>{f0(g["vol"]) if g["nm"] else ("0" if not g["nnp"] else "not pulled")}</b></td><td style="padding:2px 6px">{money(g["wcpc"]) if g["wcpc"] else "–"}</td><td style="padding:2px 6px;font-size:10.5px">{st(g)}</td></tr>' for g in A1)
    return page('04 · Ad group architecture',f'''<h1 style="font-size:28px;margin:4px 0 6px">20 ad groups, all about <span class="a">becoming a longevity instructor.</span></h1>
<div class="card" style="padding:4px 14px"><table style="font-size:11.5px"><tr><th>#</th><th>Ad group</th><th>Lead keyword</th><th>Kws</th><th>US vol / mo</th><th>Wtd CPC*</th><th>Semrush status</th></tr>{rows}
<tr><td></td><td><b>Total</b></td><td></td><td>{len(A1_KW)}</td><td><b>{f0(A1_VOL)}</b></td><td><b>{money(A1_WCPC)}</b></td><td style="font-size:10.5px">{MN} measured · {ZN} at 0 · {NPN} not pulled</td></tr></table></div>''','*ESTIMATE: Σ(volume × CPC) ÷ Σ volume of terms with a CPC. Phrase match, US, English, Search network. L20 runs only after a legal check. Terms shared with Area 2 ad group 08 run in Area 1 only at launch.')
def S1_budget():
    rows=''.join(f'<span class="pill">{g["n"]} {g["name"]}: ${a1_alloc(g):,}</span>' for g in A1)
    sc=[('Test',3000),('Learn',6000),('Scale',10000)]
    cards=''.join(f'<div class="card" {"style=\"outline:3px solid #1a1aff\"" if b==6000 else ""}><div class="lab">{n}{" · recommended" if b==6000 else ""}</div><div style="font-size:13px;margin-top:4px">Area 2 plan ${b:,} + Area 1 ${A1_BUD:,}</div><div class="big" style="font-size:30px">${b+A1_BUD:,} / mo</div><div style="font-size:11.5px;color:#b26b00">Area 1 part is an ESTIMATE</div></div>' for n,b in sc)
    return page('05 · Bidding and budget allocation',f'''<h1 style="font-size:30px;margin:6px 0 10px">Own the top slot on every exact-fit term, <span class="a">for ${A1_BUD:,} a month.</span></h1>
<div class="grid" style="grid-template-columns:1fr 1fr;gap:14px"><div class="card" style="padding:12px 18px"><div class="lab">Bidding</div><ul style="font-size:13.5px;line-height:1.5"><li>Phrase and exact match, top-of-page target, max CPC near each term's Semrush CPC ($2.66–$5.76 on measured terms)</li><li>Measured demand is small ({f0(A1_VOL)} a month), so full coverage is affordable: Σ(volume × CPC) = <b>${A1_VAL:,.0f}</b> a month, including brand terms <span style="color:{AMB}">ESTIMATE</span>, an upper bound that assumes every search is clicked</li><li>Groups not pulled yet start on the same $150 floor used in Area 2, and are resized once Semrush volumes are in</li><li>L20 competitor terms: $0 until a legal check</li></ul></div>
<div class="card" style="padding:12px 18px"><div class="lab">Area 1 allocation · max($150 floor, group Σ(volume × CPC)) · ESTIMATE</div><div style="margin-top:4px">{rows}</div></div></div>
<div class="grid" style="grid-template-columns:repeat(3,1fr);gap:12px;margin-top:12px">{cards}</div>''','Area 2 scenarios ($3,000 / $6,000 / $10,000) are unchanged from the original plan. Area 1 is added on top. Semrush US, 10 Dec 2026.')
def S1_neg():
    ex=[('longevity medicine course',),('longevity medicine certification',),('longevity coach denver',),('cissy health china longevity clinic jci certification',),('longevity coach salary',),('longevity coach jobs',),('coach for men longevity',)]
    li=''.join(f'<li><span class="m">"{k}"</span> {f0(SR[k]["vol"])}/mo{(" at "+money(SR[k]["cpc"])) if SR[k]["cpc"] else ""}: {why}</li>' for k,why in [('longevity medicine course','clinical intent; this program is non-clinical'),('longevity medicine certification','clinical intent; this program is non-clinical'),('longevity coach denver','looking to hire a local coach'),('longevity coach salary','job research, not buyers'),('longevity coach jobs','job seekers, not buyers'),('coach for men longevity','fragrance searches (Coach perfume)')])
    neg=['medicine','doctors','physician','clinic','jci','near me','denver','dallas','salary','jobs','free','cheap','perfume','cologne','edt','supplement','nmn','reddit','spencer (until phase 2)','harvard (until phase 2)','stanford (until phase 2)']
    use=['Professional certificate','Longevity advisory practice','Become a longevity instructor','Teach and advise on longevity','Online, instructor-led','Six courses, practicum and capstone','Issued through Bar-Ilan Akadima, in partnership with eTeacher']
    never=['Accreditation or "official university certificate" claims','University degree claims','Calling the designation final (it is proposed)','Income, discount or outcome promises','Competitor names in ad text','Medical or clinical claims']
    return page('06 · Negatives and approved terminology',f'''<h1 style="font-size:30px;margin:6px 0 10px">What Area 1 <span class="a">doesn't buy, and how it speaks.</span></h1>
<div class="grid" style="grid-template-columns:1.15fr 1fr;gap:14px"><div><div class="card" style="padding:12px 18px"><div class="lab">Excluded demand (real US volume)</div><ul style="font-size:13px;line-height:1.45">{li}</ul></div>
<div class="card" style="padding:12px 18px;margin-top:10px"><div class="lab">Negative keyword list</div><div style="margin-top:6px">{"".join(f'<span class="pill" style="font-size:11.5px">{x}</span>' for x in neg)}</div></div></div>
<div><div class="card" style="padding:12px 18px"><div class="lab">Approved Bar-Ilan Akadima wording</div><ul style="font-size:13px;line-height:1.45">{"".join(f"<li>{x}</li>" for x in use)}</ul></div>
<div class="card warn" style="padding:12px 18px;margin-top:10px"><div class="lab">Never in Area 1 ads</div><ul style="font-size:13px;line-height:1.45">{"".join(f"<li>{x}</li>" for x in never)}</ul></div></div></div>''','Semrush US, 10 Dec 2026. Area 1 ad text, keywords and sitelinks are checked automatically before every render.')
def S2_expansion():
    rows=''.join(f'<tr><td><b style="color:#1a1aff">{g["n"]}</b></td><td>{g["name"]}</td><td class="m">"{g["q"]}"</td><td>{len(g["kws"])}</td><td><b>{f0(g["vol"])}</b></td><td>{money(g["wcpc"])}</td><td>{", ".join(g["parents"])}</td></tr>' for g in GX)
    return page('16 · Expansion · ad groups 11–19',f'''<h1 style="font-size:32px;margin:8px 0 8px">Nine tighter ad groups, <span class="a">from the same 190 keywords.</span></h1>
<div class="card" style="padding:8px 18px"><table style="font-size:13px"><tr><th>#</th><th>Ad group</th><th>Lead keyword</th><th>Keywords</th><th>US vol / mo</th><th>Weighted CPC*</th><th>Split from</th></tr>{rows}</table></div>
<div class="sub" style="font-size:12.5px;margin-top:8px">Every keyword here is already in the 190-keyword Semrush US universe; no new numbers. At launch each term runs in one ad group only: a term moved into groups 11–19 is added as a negative in its parent group, so the original 10 groups, {f0(TV)} searches a month, budget scenarios and allocations are unchanged. Tighter groups let each ad repeat the searcher's words. *ESTIMATE: Σ(volume × CPC) ÷ Σ volume of terms with a CPC.</div>''',PULL)
def S_sources_v4():
    h=S_sources()
    extra=['Area 1 (longevity instructor and biohacking certification): Semrush US kmt_longevity_certification, kmt_longevity_coach, kmt_longevity_coach_certification, kmt_longevity_course, keyword_overview_bulk, raw/b1.txt zero-volume lists (pulled 10 Dec 2026)',
           'Not pulled: instructor, teacher, biohacking and anti-aging terms. Semrush connector, 11 Dec 2026: "no API units left"']
    h=h.replace('<ul style="font-size:13px">','<ul style="font-size:11px;line-height:1.35">'+''.join(f'<li>{x}</li>' for x in extra),1)
    h=h.replace('</style>','ul li{font-size:12.5px!important;line-height:1.4!important;margin:2px 0!important}</style>',1)
    h=h.replace('<li>Real landing page URL.','<li>Pull the Area 1 terms marked "not pulled" in Semrush US and resize those groups</li><li>Real landing page URL.',1)
    return h
# ======================= render
from playwright.sync_api import sync_playwright
TPL='file:///workspace/gdeck/src/slide-builder/template.html'
OUT=os.path.abspath('../out/slides'); TMP=os.path.abspath('../tmp'); AUD=os.path.abspath('../audit')
for d in (OUT,TMP,AUD): os.makedirs(d,exist_ok=True)
BADGE_JS='''t=>{let b=document.getElementById("srbadge");if(b)b.remove();b=document.createElement("div");b.id="srbadge";b.textContent=t;
b.style.cssText="position:absolute;right:60px;top:38px;z-index:50;font:600 12px/1 -apple-system,Inter,Helvetica,Arial,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#1a1aff;background:#fff;border:1px solid #dfe3f0;border-radius:999px;padding:9px 14px;box-shadow:0 4px 14px rgba(15,18,30,.06)";document.body.appendChild(b)}'''
def render_ads(pg,items,prefix):
    files=[]; texts={}
    for g,adf,metaf,badgef in items:
        for mode in ['desktop','mobile']:
            d=adf(g,mode); json.dump(d,open(f'{AUD}/{prefix}_{g["n"]}_{mode}.json','w'))
            pg.goto(TPL); pg.add_style_tag(content='.stats{visibility:hidden}')
            pg.evaluate('d=>{window.__SLIDE__=d;window.__renderSlide();}',d); pg.wait_for_timeout(60)
            if mode=='mobile':
                pg.evaluate('h=>{const m=document.querySelector(".meta-panel");m.insertAdjacentHTML("beforeend",h)}',metaf(g))
                pg.evaluate('()=>{const h=document.querySelector(".meta-panel h1");let fs=parseFloat(getComputedStyle(h).fontSize);const lh=()=>parseFloat(getComputedStyle(h).lineHeight)||fs*1.05;while(h.offsetHeight>2.2*lh()&&fs>30){fs-=2;h.style.fontSize=fs+"px"}}')
            else: pg.evaluate(BADGE_JS,badgef(g))
            # overflow check: nothing outside 1440x810
            ov=pg.evaluate('()=>{let o=[];document.querySelectorAll("body *").forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.height&&(r.right>1441||r.bottom>811))o.push(e.className+":"+Math.round(r.right)+"x"+Math.round(r.bottom))});return o.slice(0,5)}')
            if ov: print('OVERFLOW',prefix,g['n'],mode,ov)
            texts[(g['n'],mode)]=pg.evaluate('()=>document.body.innerText')
            f=f'{TMP}/{prefix}_{g["n"]}_{mode}.png'; pg.screenshot(path=f,clip=dict(x=0,y=0,width=1440,height=810)); files.append(f)
    return files,texts
def render_html(pg,h,name):
    open(f'{AUD}/{name}.html','w').write(h); pg.goto('file://'+f'{AUD}/{name}.html'); pg.wait_for_timeout(100)
    ov=pg.evaluate('()=>{let o=[];document.querySelectorAll(".card,.wrap,table,h1,.src").forEach(e=>{if(e.scrollHeight>e.clientHeight+2&&getComputedStyle(e).overflow=="hidden")o.push("clip:"+e.className);const r=e.getBoundingClientRect();if(r.bottom>811||r.right>1441)o.push("out:"+e.tagName+"."+e.className+":"+Math.round(r.bottom))});return o}')
    # collision: wrap content bottom vs source line top
    col=pg.evaluate('()=>{const s=document.querySelector(".src");const w=document.querySelector(".wrap");if(!s||!w)return null;let mb=0;w.querySelectorAll("*").forEach(e=>{const r=e.getBoundingClientRect();if(r.height)mb=Math.max(mb,r.bottom)});return [Math.round(mb),Math.round(s.getBoundingClientRect().top)]}')
    if ov: print('LAYOUT',name,ov)
    if col and col[0]>col[1]-4: print('COLLIDE',name,col)
    txt=pg.evaluate('()=>{const c=document.body.cloneNode(true);c.querySelectorAll(".src,.foot").forEach(e=>e.remove());return c.innerText}')
    f=f'{TMP}/{name}.png'; pg.screenshot(path=f); return f,txt
V3_STRAT=lambda DA,DB:[S_insight(),S_data(),S_audience(),S_universe(),S_longevity(),S_direct(),S_cpc1(),S_cpc2(),S_admsg(),S_structure(),S_budget(),S_neg(),S_market(),S_dcards(DA,'University and medical-center programs','Category research'),S_dcards(DB,'Longevity-branded certifications','Category research'),S_bands(),S_gaps()]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); ctx=b.new_context(viewport=dict(width=1440,height=810),device_scale_factor=2); pg=ctx.new_page()
    DA=[x for x in DIRECT if x['direct_group'].startswith('University')]; DB=[x for x in DIRECT if x['direct_group'].startswith('Longevity')]
    if MODE=='v3check':
        os.makedirs(f'{TMP}/v3',exist_ok=True); fs=[]
        for i,h in enumerate(V3_STRAT(DA,DB)): f,_=render_html(pg,h,f'v3_{i:02d}'); fs.append(f)
        json.dump(fs,open(f'{TMP}/v3list.json','w')); b.close(); sys.exit()
    a1_files,a1_txt=render_ads(pg,[(g,ad1,meta1,badge1) for g in A1],'a1')
    a2o_files,a2o_txt=render_ads(pg,[(g,ad,mobile_meta_extra,badge_v3) for g in G],'a2o')
    a2x_files,a2x_txt=render_ads(pg,[(g,ad2x,meta2x,lambda g:badge2(*[(x['vol'],x['cpc']) for x in g['kws'] if x['k']==g['q']][0])) for g in GX],'a2x')
    slides=[]; a1_slide_txt=[]
    f,_=render_html(pg,S_cover(f'file://{TMP}/a1_L01_desktop.png'),'s_cover'); slides.append(f)
    f,_=render_html(pg,S_overview(),'s_overview'); slides.append(f)
    for i,h in enumerate([S1_opp(),S1_demand(),S1_price(),S1_groups(),S1_budget(),S1_neg()]):
        f,t=render_html(pg,tag(1,h),f's_a1_{i}'); slides.append(f); a1_slide_txt.append(t)
    slides+=a1_files
    for i,h in enumerate(V3_STRAT(DA,DB)+[S2_expansion()]):
        f,_=render_html(pg,tag(2,h),f's_a2_{i:02d}'); slides.append(f)
    slides+=a2o_files+a2x_files
    f,_=render_html(pg,S_sources_v4(),'s_sources'); slides.append(f)
    b.close()
# ---------------- automated checks
bad=[]
for g in A1:
    blob=json.dumps(ad1(g,'desktop'))+json.dumps(ad1(g,'mobile'))+meta1(g)+badge1(g)+' '.join(k['k'] for k in g['kws'])
    if FORBID.search(blob): bad.append(('A1 ad/kw',g['n'],FORBID.findall(blob)))
for k,t in a1_txt.items():
    if FORBID.search(t): bad.append(('A1 mockup DOM',k,FORBID.findall(t)))
for i,t in enumerate(a1_slide_txt):
    if FORBID.search(t): bad.append(('A1 strategy slide',i,[m for m in re.findall(r'.{30}(?:health|wellness).{30}',t,re.I|re.S)]))
claims=[]
for name,TX in [('a1',a1_txt),('a2o',a2o_txt),('a2x',a2x_txt)]:
    for k,t in TX.items():
        if CLAIMS.search(t): claims.append((name,k,CLAIMS.findall(t)))
print('CHECK forbidden words in Area 1:', 'PASS' if not bad else bad)
print('CHECK accreditation/degree claims in all 78 mockups:', 'PASS' if not claims else claims)
assert not bad and not claims
assert len(a1_files)==40 and len(a2o_files)==20 and len(a2x_files)==18
for f in os.listdir(OUT): os.remove(os.path.join(OUT,f))
for i,f in enumerate(slides,1): shutil.copy(f,f'{OUT}/slide-{i:02d}.png')
json.dump(dict(total=len(slides),a1_groups=len(A1),a1_mock=len(a1_files),a2_groups=len(G)+len(GX),a2_mock=len(a2o_files)+len(a2x_files),A1_VOL=A1_VOL,A1_WCPC=A1_WCPC,A1_VAL=A1_VAL,A1_BUD=A1_BUD),open('../out/summary.json','w'),indent=1)
print('slides',len(slides))
