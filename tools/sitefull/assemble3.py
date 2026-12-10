import re
def between(s,a,b):
    i=s.find(a); j=s.find(b,i); assert i>=0 and j>i,(a,b); return s[i:j]
t=open('index.tpl2.html').read()
head,rest=t.split('<main id="main">',1)
body,tail=rest.split('</main>',1)
secs=dict((m.group(1),m.group(0)) for m in re.finditer(r'<section[^>]*id="([a-z]+)".*?</section>',body,re.S))
def v(n): return f'<video muted loop playsinline preload="none" data-lazy data-src="assets/video/{n}.mp4" data-poster="assets/video/{n}.jpg" poster="assets/video/{n}.jpg" aria-hidden="true"></video>'
hero=secs['top'].replace('<p>Issued through Bar-Ilan Akadima and Health 360, in partnership with eTeacher.</p>','<p class="issuer">Issued through Bar-Ilan Akadima and Health 360, in partnership with eTeacher</p>\n    <p>A structured professional-training and certification program for professionals who want to expand their existing field of practice through a specialization in longevity and wellbeing.</p>')
aud=secs['audience']
learn=secs['learn'];out=secs['outcomes']
three=between(out,'<div class="three">','<details').rstrip()
emp=re.search(r'<details class="c".*?</details>',out,re.S).group(0)
learn=learn[:learn.rfind('</div></section>')]+'<h3 class="sub">Professional applications</h3><p class="lead">Within their existing qualifications, role, and the program’s approved non-clinical scope.</p>'+three+emp+'</div></section>'
fmt=secs['format']
laptop=between(fmt,'<div class="laptop">','<div class="phone">').rstrip()
phone=between(fmt,'<div class="phone">','<p class="note">').rstrip()
phone=phone[:phone.rfind('</div>')]
facts=re.search(r'<ul class="facts">.*?</ul>',fmt,re.S).group(0)
cur=secs['curriculum']
cur=cur.replace('<p class="lead">Four stages, six courses, then a supervised practicum and capstone. Open any course for its full description.</p>',
 '<div class="split top"><div><p class="lead">Four stages: six courses, then a supervised practicum and capstone portfolio. Synchronous online instruction delivered by trained instructors from the eTeacher team.</p>'+facts.replace('class="facts"','class="plain"')+'</div><div>'+laptop+'<p class="note">Illustrative mockup of a live online lesson.</p></div></div>')
cur=cur.replace('<h2>The six courses</h2>','<h2>The six courses and the practicum</h2>')
cols=['#7AB2EC','#3D6394','#68D8C8','#7AB2EC','#3D6394','#68D8C8','#006EFF']
names=['The Science of Longevity','Food as Medicine','Habits That Shape Health','Sleep, Stress, and Healthy Aging','Purpose, Meaning, and Emotional Wellbeing','Social Connection and Longevity','Supervised practicum and capstone']
cx,cy=300,300;rings='';nodes=''
for i in range(7):
    rx=78+i*31; ry=round(rx*.38,1)
    p=f'M {cx-rx},{cy} a {rx},{ry} 0 1,0 {2*rx},0 a {rx},{ry} 0 1,0 {-2*rx},0'
    rings+=f'<path id="r{i}" d="{p}" fill="none" stroke="{cols[i]}" stroke-opacity="{.85 if i==6 else .55}" stroke-width="{2.2 if i==6 else 1.1}"/>'
    lab=str(i+1).zfill(2) if i<6 else 'P'
    nodes+=f'<g><circle r="22" fill="{cols[i]}" opacity=".14"/><circle r="13" fill="#02091C" stroke="{cols[i]}" stroke-width="1.6"/><text text-anchor="middle" dy="4" font-size="11" fill="#fff" font-family="Inter,sans-serif" font-weight="600" transform="rotate(14)">{lab}</text><animateMotion dur="{18+i*5}s" begin="{-(i*2.3):.1f}s" repeatCount="indefinite"><mpath href="#r{i}"/></animateMotion></g>'
svg=f'''<svg class="orbit" viewBox="0 0 600 600" role="img" aria-label="The six courses and the practicum around the advisor method: assess, plan, support, review, within scope and referral"><defs><radialGradient id="core"><stop offset="0" stop-color="#7AB2EC" stop-opacity=".9"/><stop offset=".45" stop-color="#3D6394" stop-opacity=".45"/><stop offset="1" stop-color="#02091C" stop-opacity="0"/></radialGradient></defs>
<g transform="rotate(-14 300 300)"><ellipse cx="300" cy="300" rx="292" ry="112" fill="none" stroke="#68D8C8" stroke-dasharray="3 7" stroke-opacity=".7"/>{rings}<circle cx="300" cy="300" r="78" fill="url(#core)"/><circle cx="300" cy="300" r="46" fill="#02091C" stroke="#7AB2EC" stroke-width="1.2"/>{nodes}</g>
<text x="300" y="297" text-anchor="middle" font-family="Inter,sans-serif" font-size="9.5" letter-spacing="1.5" fill="#E8F1FF">ASSESS · PLAN</text><text x="300" y="311" text-anchor="middle" font-family="Inter,sans-serif" font-size="9.5" letter-spacing="1.5" fill="#E8F1FF">SUPPORT · REVIEW</text><text x="300" y="470" text-anchor="middle" font-family="Inter,sans-serif" font-size="10" letter-spacing="2" fill="#68D8C8">SCOPE AND REFERRAL</text></svg>'''
legend='<ol class="legend">'+''.join(f'<li><b style="color:{cols[i]}">{str(i+1).zfill(2) if i<6 else "P"}</b>{names[i]}</li>' for i in range(7))+'</ol>'
meth=secs['methodology']
cyc=between(meth,'<div class="cycle">','<p class="frame">').rstrip()
frame=re.search(r'<p class="frame">.*?</p>',meth,re.S).group(0)
mfacts=re.search(r'<ul class="facts">.*?</ul>',meth,re.S).group(0)
asm=secs['assessment']
weights=re.search(r'<ul class="weights">.*?</ul>',asm,re.S).group(0)
wnote=re.search(r'<p class="note">Suggested.*?</p>',asm,re.S).group(0)
meth=f'''<section id="methodology" class="dark"><div class="wrap"><span id="method"></span>
  <p class="eyebrow">Methodology</p><h2>Methodology</h2>
  <p class="lead">Each course will build on knowledge and tools introduced in the previous courses. A continuous professional-practice strand runs through the whole program.</p>
  <div class="orbitwrap"><div>{svg}</div><div>{legend}</div></div>
  {cyc}
  {frame}
  {mfacts}
  <div class="split top" style="margin-top:36px"><div><h3 class="sub" style="margin-top:0">How assessment works</h3><p class="lead">Participant achievement will be evaluated throughout the program rather than through attendance alone.</p>{weights.replace('class="weights"','class="weights onDark"')}{wnote}</div><div class="media">{v('n-stage-4')}</div></div>
</div></section>'''
cert=secs['certificate']
fac_roles=[('Course 1','The Science of Longevity'),('Course 2','Nutrition and Food as Medicine'),('Course 3','Behavior Change and Habits'),('Course 4','Sleep, Stress, and Healthy Aging'),('Courses 5 and 6','Purpose, Emotional Wellbeing and Social Connection')]
cards=''.join(f'<figure class="fac"><!-- PLACEHOLDER: illustrative generated portrait, not a real instructor --><img src="assets/img/faculty/placeholder-{i+1}.jpg" alt="Illustrative instructor portrait" loading="lazy" width="600" height="800"><figcaption><span>{a}</span>{b}</figcaption></figure>' for i,(a,b) in enumerate(fac_roles))
fac=f'''<section id="faculty"><div class="wrap">
  <p class="eyebrow">Faculty</p><h2>Faculty</h2>
  <p class="lead">Taught by trained instructors from the eTeacher team. Core content developed or approved by Health 360 subject-matter experts.</p>
  <div class="facs">{cards}</div>
  <p class="note">Illustrative portraits. Instructor names to be confirmed.</p>
  <ul class="plain"><li>An academic director appointed or approved by Bar-Ilan Akadima and Health 360 holds responsibility for the syllabus, professional scope, assessment standards, and certification decisions.</li><li>Supervisors and assessors meet qualification criteria approved by the academic director.</li></ul>
</div></section>'''
about=secs['about'];films=secs['moments']
fstrip=between(films,'<div class="strip">','</div></section>')
about=about[:about.rfind('</div></section>')]
about=re.sub(r'<div class="strip">.*$','',about,flags=re.S)+fstrip+'</div></section>'
about=about.replace('<h2>About us</h2>','<h2>About the partners</h2>').replace('<p class="eyebrow">About us</p>','<p class="eyebrow">About the partners</p>')
adm=secs['admissions']
tui=secs['tuition'].replace('<p class="eyebrow">Tuition</p><h2>Tuition</h2>','<p class="eyebrow">Tuition</p><h2>Tuition and what you get</h2>')
admblock=re.search(r'<ul class="plain">.*?</details>',adm,re.S).group(0)
k=tui.rfind('</div>\n</div></section>'); assert k>0
tui=tui[:k]+'</div>\n  <div class="split top" style="margin-top:36px"><div>'+phone+'</div><div><h3 class="sub" style="margin-top:0">Admissions and pathways</h3>'+admblock+'</div></div>\n</div></section>'
order=[hero,aud,learn,cur,meth,cert,fac,about,tui,secs['faq'],secs['journal'],secs['register']]
t=head+'<main id="main">\n'+'\n'.join(order)+'\n</main>'+tail
t=re.sub(r'<nav class="nav" aria-label="Main">.*?</nav>','<nav class="nav" aria-label="Main"><a href="#audience">Who it\'s for</a><a href="#learn">What you\'ll learn</a><a href="#curriculum">Courses</a><a href="#methodology">Methodology</a><a href="#certificate">Certificate</a><a href="#faculty">Faculty</a><a href="#about">Partners</a><a href="#tuition">Tuition</a><a href="#faq">FAQ</a><a href="#journal">Journal</a></nav>',t,flags=re.S)
t=re.sub(r'<nav class="mnav".*?</nav>','<nav class="mnav" id="mnav" aria-label="Mobile" aria-hidden="true"><a href="#audience">Who it\'s for</a><a href="#learn">What you\'ll learn</a><a href="#curriculum">The six courses</a><a href="#methodology">Methodology</a><a href="#certificate">The certificate</a><a href="#faculty">Faculty</a><a href="#about">About the partners</a><a href="#tuition">Tuition</a><a href="#faq">FAQ</a><a href="#journal">Journal</a><a class="btn" href="#register">Request program information</a></nav>',t,flags=re.S)
t=t.replace('full.css?v=1','full.css?v=2')
open('index.tpl3.html','w').write(t)
print(len(t))
