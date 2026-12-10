import json, os, sys
from groups import G, PN
from playwright.sync_api import sync_playwright
OUT='/workspace/gdeck/site/slides'; os.makedirs(OUT,exist_ok=True)
TPL='file:///workspace/gdeck/src/slide-builder/template.html'
PULL=sys.argv[1] if len(sys.argv)>1 else '10 Dec 2026, 09:31 Israel time'
DOM='longevitylifeacademy.com/certificate'
def ad(g,mode):
    sl=[(g['h'][1],g['d'][2]),(g['h'][2],g['d'][3]),(g['h'][3],"Six courses. Supervised practicum and capstone."),(g['h'][4],"Admission for relevant professionals. Apply now.")]
    return dict(n=g['n'],name=g['name'],nameLines=g['nl'],query=g['q'],domainShown=DOM+' (placeholder)',
      headline=f"{g['h'][0]} — {g['h'][1]}",desc=f"{g['d'][0]} {g['d'][1]}",descShort=g['d'][0],
      sitelinks=[dict(t=a,d=b) for a,b in sl],tabs=["All","News","Videos","Books","Forums","Images","More"],
      counts=dict(results='',secs=''),competitor=dict(zip(['name','host','heading','snippet'],g['comp'])),match='Phrase',mode=mode)
CSS='''*{box-sizing:border-box;margin:0;padding:0}html,body{width:1440px;height:810px;background:#f1f1f3;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased;color:#0c0d10;overflow:hidden}
.k{font-size:13px;letter-spacing:.22em;color:#606770;font-weight:600;text-transform:uppercase}.k b{color:#1a1aff}
.wrap{position:absolute;left:80px;top:60px;right:80px;bottom:56px}
h1{font-size:50px;line-height:1.05;font-weight:800;letter-spacing:-.01em;margin:18px 0 10px}h1 .a{color:#1a1aff}
.sub{font-size:19px;color:#5b6474;line-height:1.45;max-width:1100px}
.card{background:#fff;border-radius:14px;box-shadow:0 18px 50px rgba(15,18,30,.08),0 4px 14px rgba(15,18,30,.05);padding:22px 26px}
table{width:100%;border-collapse:collapse;font-size:14.5px}th{text-align:left;font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:#7a818d;font-weight:600;padding:8px 10px;border-bottom:1px solid #dadce0}
td{padding:8px 10px;border-bottom:1px solid #ececf0}td.m{font-family:"SF Mono",Menlo,Consolas,monospace;color:#1a1aff;font-size:13.5px}td.p{color:#b0b4bd;font-style:italic}
.foot{position:absolute;left:80px;right:80px;bottom:26px;font-size:12px;color:#7a818d;display:flex;justify-content:space-between}
.grid{display:grid;gap:18px}.pill{display:inline-block;background:#eef0ff;color:#1a1aff;border-radius:20px;padding:4px 12px;font-size:13px;font-weight:600;margin:3px 4px 3px 0}
.big{font-size:40px;font-weight:800;color:#1a1aff}.lab{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#7a818d;font-weight:600}
li{margin:6px 0 6px 20px;font-size:17px;line-height:1.4}.warn{background:#fff6e5;border-left:4px solid #f5a623}
'''
FOOT=f'<div class="foot"><span>{PN}</span><span>Google Ads · Search strategy · Dec 2026</span></div>'
def page(k,body): return f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="wrap"><div class="k">{k}</div>{body}</div>{FOOT}</body></html>'
KW=[("longevity certification","01"),("longevity coach certification","02"),("longevity coach","02"),("how to become a longevity coach","03"),("become a longevity coach","03"),
("health coach certification","04"),("certified health coach","04"),("health coach training program","04"),("nbhwc","04"),
("wellness coach certification","05"),("wellness certification online","05"),("nutrition coach certification","06"),("healthy aging certification","07"),
("lifestyle medicine certification","07"),("longevity course online","07"),("sleep coach certification","08"),("certificate in wellbeing","09"),
("positive psychology certification","09"),("behavior change certification","10"),("iin health coach","Comp."),("precision nutrition certification","Comp."),("wellcoaches","Comp.")]
def slides_strategy(first_png):
    S=[]
    S.append(f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div style="position:absolute;left:64px;top:150px;width:640px"><div class="k">Google Ads · Search campaign strategy</div>
<h1 style="font-size:44px">Professional Certificate in Longevity and Lifelong Wellbeing Advisory Practice<br><span class="a">search strategy and ad previews.</span></h1>
<div class="sub" style="font-size:17px">US search campaign for professionals who want to become a Certified Longevity and Lifelong Wellbeing Advisor (proposed designation). Issued through Bar-Ilan Akadima and Health 360, in partnership with eTeacher, subject to final institutional approval.</div></div>
<img src="{first_png}" style="position:absolute;right:40px;top:200px;width:700px;border-radius:10px">
<div class="foot" style="bottom:40px"><span><b style="color:#4285f4">G</b> Search · Sponsored</span><span>10 ad groups · 20 mockups · US · December 2026</span></div></body></html>''')
    S.append(page('01 · Audience and offer',f'''<h1>Who we target: <span class="a">professionals,</span> not consumers.</h1>
<div class="grid" style="grid-template-columns:1fr 1fr;margin-top:18px">
<div class="card"><div class="lab">Audience (US)</div><ul style="margin-top:8px"><li>Health and wellness coaches</li><li>Nurses and dietitians (non-clinical advisory scope)</li><li>Fitness and wellness professionals</li><li>Career changers with a relevant qualification</li></ul>
<div class="lab" style="margin-top:14px">Excluded</div><ul><li>Consumer "how to live longer" searches</li><li>Supplement, product and clinic searches</li></ul></div>
<div class="card"><div class="lab">What they buy</div><ul style="margin-top:8px"><li>The Science of Longevity</li><li>Food as Medicine</li><li>Habits That Shape Health</li><li>Sleep, Stress, and Healthy Aging</li><li>Purpose, Meaning, and Emotional Wellbeing</li><li>Social Connection and Longevity</li><li>Supervised practicum and capstone</li></ul>
<div class="sub" style="font-size:14px;margin-top:8px">Online, instructor-led. Non-clinical. No price, dates or accreditation claims in ads.</div></div></div>'''))
    S.append(page('02 · Data source and status',f'''<h1>Every number comes from <span class="a">Semrush, US database.</span></h1>
<div class="card warn" style="margin-top:20px"><div class="lab">Status at {PULL}</div>
<div style="font-size:22px;font-weight:700;margin:8px 0">The Semrush API returned "no API units left" for every keyword, paid-search and traffic report.</div>
<div class="sub" style="font-size:16px">Reports blocked: phrase_these (volume, CPC, competition), phrase_kdi (difficulty), phrase_related and phrase_fullsearch (expansions), resource_adwords (competitor paid keywords and spend), traffic summary. No Similarweb account is connected.<br><br>
So this version shows no volumes, CPCs or spend. The columns are marked PENDING and fill in from Semrush (US) once API units are topped up at semrush.com/mcp-access. No benchmark or estimated figure is used in their place.</div></div>'''))
    rows=''.join(f'<tr><td class="m">{k}</td><td>{a}</td><td class="p">pending</td><td class="p">pending</td><td class="p">pending</td><td class="p">pending</td></tr>' for k,a in KW)
    S.append(page('03 · Keyword universe · Semrush US',f'''<h1 style="font-size:30px;margin:6px 0 8px">Keyword universe: <span class="a">22 professional terms.</span></h1>
<div class="card" style="padding:10px 18px"><table style="font-size:12.5px"><tr><th>Keyword</th><th>Ad group</th><th>US volume</th><th>CPC (USD)</th><th>Competition</th><th>KD %</th></tr>{rows}</table></div>'''.replace('<td','<td style="padding:3px 10px"')))
    agrows=''.join(f'<tr><td><b style="color:#1a1aff">{g["n"]}</b></td><td>{g["name"]}</td><td class="m">"{g["q"]}"</td><td>/{g["path"]}</td></tr>' for g in G)
    S.append(page('04 · Campaign structure',f'''<h1 style="font-size:38px">10 ad groups, <span class="a">phrase match,</span> US only.</h1>
<div class="grid" style="grid-template-columns:1.6fr 1fr"><div class="card" style="padding:12px 20px"><table style="font-size:14px"><tr><th>#</th><th>Ad group</th><th>Lead query</th><th>Path</th></tr>{agrows}</table></div>
<div class="card"><div class="lab">Settings</div><ul style="margin-top:6px;font-size:15px"><li>Location: United States</li><li>Language: English</li><li>Search network only</li><li>Phrase match first, exact for top terms</li><li>One RSA per group</li></ul>
<div class="lab" style="margin-top:12px">Negative keywords</div><div style="margin-top:6px">{''.join(f'<span class="pill">{x}</span>' for x in ['free','jobs','salary','supplement','clinic','near me','pills','how to live longer','reddit'])}</div></div></div>'''))
    comps=[("Institute for Integrative Nutrition","integrativenutrition.com"),("Precision Nutrition","precisionnutrition.com"),("Wellcoaches","wellcoachesschool.com"),("Duke Integrative Medicine","dukeintegrativemedicine.org"),("ACE","acefitness.org"),("NBHWC (board, not a program)","nbhwc.org")]
    crow=''.join(f'<tr><td><b>{a}</b></td><td class="m">{b}</td><td class="p">pending</td><td class="p">pending</td><td class="p">pending</td></tr>' for a,b in comps)
    S.append(page('05 · Competitor programs · Semrush US',f'''<h1 style="font-size:38px">Who already buys <span class="a">these searches.</span></h1>
<div class="card" style="margin-top:14px"><table><tr><th>Program</th><th>Domain</th><th>Paid keywords</th><th>Paid traffic</th><th>Est. ad spend / mo</th></tr>{crow}</table></div>
<div class="sub" style="font-size:15px;margin-top:14px">Source to use: Semrush resource_adwords and domain overview, US database. Pending API units. Competitor brand terms are bid on only after a legal check.</div>'''))
    S.append(page('06 · Budget scenarios',f'''<h1 style="font-size:38px">Budget scenarios. <span class="a">Clicks fill in from Semrush CPCs.</span></h1>
<div class="grid" style="grid-template-columns:1fr 1fr 1fr;margin-top:16px">
{''.join(f'<div class="card"><div class="lab">{n}</div><div class="big">${b:,} / mo</div><div style="margin-top:10px;font-size:15px">Clicks / mo: <b>ESTIMATE</b> = ${b:,} ÷ weighted avg CPC</div><div style="font-size:15px;margin-top:6px;color:#b0b4bd;font-style:italic">CPC pending Semrush US pull</div></div>' for n,b in [('Test',3000),('Learn',6000),('Scale',10000)])}</div>
<div class="card" style="margin-top:18px"><div class="lab">Method</div><ul style="font-size:15px"><li>Weighted avg CPC = Σ(volume × CPC) ÷ Σ volume, per ad group (Semrush US)</li><li>Budget split by each group's share of Σ(volume × CPC), capped at the group's volume</li><li>Budget levels are planning inputs, not recommendations from data. Clicks are an ESTIMATE until live.</li></ul></div>'''))
    return S
def closing():
    return page('Next steps',f'''<h1>To finish <span class="a">this deck.</span></h1>
<div class="card" style="margin-top:16px"><ul><li>Top up Semrush API units, then pull volume, CPC, competition and KD (US) for the 22 terms and expansions</li><li>Pull paid keywords and spend for the 5 competitor programs</li><li>Fill clicks per scenario (ESTIMATE = budget ÷ CPC)</li><li>Set the real landing page URL. longevitylifeacademy.com/certificate is a placeholder</li><li>Bar-Ilan and eTeacher sign-off on program name, issuer line and proposed designation</li></ul></div>
<div class="sub" style="font-size:14px;margin-top:16px">All ads: headlines ≤ 30 characters, descriptions ≤ 90. No price, dates, accreditation or health promises. The designation is proposed and subject to final institutional approval. Search results shown under the ads are illustrative.</div>''')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); ctx=b.new_context(viewport=dict(width=1440,height=810),device_scale_factor=2); pg=ctx.new_page()
    pg.goto(TPL); pg.add_style_tag(content='.stats{visibility:hidden}')
    ads=[]
    for g in G:
        for mode in ['desktop','mobile']:
            pg.evaluate('d=>{window.__SLIDE__=d;window.__renderSlide();}',ad(g,mode)); pg.wait_for_timeout(80)
            f=f'/tmp/gd_ad_{g["n"]}_{mode}.png'; pg.screenshot(path=f,clip=dict(x=0,y=0,width=1440,height=810)); ads.append(f)
    allp=[]
    for html in slides_strategy('file:///tmp/gd_ad_01_desktop.png'):
        open('/tmp/gd_s.html','w').write(html); pg.goto('file:///tmp/gd_s.html'); pg.wait_for_timeout(100)
        f=f'/tmp/gd_st_{len(allp)}.png'; pg.screenshot(path=f); allp.append(f)
    allp+=ads
    open('/tmp/gd_s.html','w').write(closing()); pg.goto('file:///tmp/gd_s.html'); f='/tmp/gd_close.png'; pg.screenshot(path=f); allp.append(f)
    import shutil
    for f in os.listdir(OUT): os.remove(os.path.join(OUT,f))
    for i,f in enumerate(allp,1): shutil.copy(f,f'{OUT}/slide-{i:02d}.png')
    print('slides',len(allp)); b.close()
