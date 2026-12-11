# Area 1 (FIRST): Longevity Instructor & Biohacking Certification Market. Data = verified Semrush US files only.
import csv, glob, re
SP='/workspace/semrush_pull'
SR={}
for f in sorted(glob.glob(SP+'/kmt_*_US.csv'))+[SP+'/keyword_overview_bulk_20_terms_US.csv']:
    for r in csv.DictReader(open(f)):
        k=r['keyword'].strip().lower()
        if k in SR: continue
        kd=r['kd'].strip().replace('%',''); kd=None if kd in ('?','n/a','') else int(float(kd))
        c=r['cpc_usd'].replace('$','').replace(',','').strip(); c=0.0 if c in ('','n/a','?') else float(c)
        SR[k]=dict(vol=int(float(r['volume'].replace(',',''))),cpc=c,kd=kd)
ZERO=set()
for f in glob.glob(SP+'/raw/*.txt'):
    for line in open(f):
        if line.startswith('#0'):
            for k in line[2:].split(';'): ZERO.add(k.strip().lower())
def kw(k):
    k=k.lower()
    if k in SR: return dict(k=k,st='m' if SR[k]['vol']>0 else 'z',**SR[k])
    if k in ZERO: return dict(k=k,st='z',vol=0,cpc=0.0,kd=None)
    return dict(k=k,st='np',vol=None,cpc=None,kd=None)
NP_NOTE='not pulled'
# ---- ad copy building blocks (no forbidden words; asserted below)
A_ISS="Issued through Bar-Ilan Akadima, in partnership with eTeacher."
A_SIX="Six courses, a supervised practicum and a capstone. Online, instructor-led."
A_LIVE="30 live online lessons of 90 minutes with expert faculty. Apply now."
A_PATH="A professional pathway to teach and advise on longevity. Apply now."
SL_APPLY=("Apply Now","Admission for relevant professionals. Apply now.")
SL_SIX=("Six Expert-Led Courses","Six courses, a supervised practicum and a capstone.")
SL_LIVE=("Live Online Lessons","30 live lessons of 90 minutes, instructor-led.")
SL_TEACH=("Become an Instructor","Train to teach longevity with a professional pathway.")
SL_BAR=("Bar-Ilan Akadima","Issued through Bar-Ilan Akadima, with eTeacher.")
SL_PRAC=("Practicum and Capstone","Supervised practice before you teach and advise.")
SL_SCI=("Evidence-Based Curriculum","Longevity science, taught by expert faculty.")
def A(n,name,nl,q,kws,h,d,sl,comp,match='Phrase',note=''):
    return dict(n=n,name=name,nl=nl,q=q,kws=[kw(k) for k in kws],h=h,d=d,sl=sl,comp=comp,match=match,note=note)
A1=[
 A('L01','Longevity Instructor Certification',['Longevity Instructor','Certification'],'longevity instructor certification',
   ['longevity instructor certification','longevity instructor','certified longevity instructor'],
   ['Become a Longevity Instructor','Longevity Instructor Pathway','Online, Instructor-Led','Six Courses Plus Practicum','Apply Now'],
   ['Train to teach longevity: a professional certificate with practicum and capstone.',A_ISS],[SL_TEACH,SL_SIX,SL_LIVE,SL_APPLY],'stanford'),
 A('L02','Become a Longevity Instructor',['Become a Longevity','Instructor'],'become a longevity instructor',
   ['become a longevity instructor','how to become a longevity instructor','become a longevity coach','how to become a longevity coach'],
   ['Become a Longevity Instructor','Teach Longevity Professionally','30 Live Online Lessons','Supervised Practicum','Apply Now'],
   ['Ready to teach longevity? Six courses, a practicum and a capstone. Apply now.',A_ISS],[SL_TEACH,SL_PRAC,SL_LIVE,SL_APPLY],'sp'),
 A('L03','Longevity Instructor Course',['Longevity Instructor','Course'],'longevity instructor course',
   ['longevity instructor course','longevity instructor training','longevity training'],
   ['Longevity Instructor Course','Learn to Teach Longevity','Six Expert-Led Courses','Online, Instructor-Led','Apply Now'],
   ['A live, instructor-led course for professionals who want to teach longevity.',A_SIX],[SL_TEACH,SL_SIX,SL_BAR,SL_APPLY],'eff'),
 A('L04','Longevity Teacher Training',['Longevity Teacher','Training'],'longevity teacher training',
   ['longevity teacher training','longevity teacher','longevity teacher certification'],
   ['Longevity Teacher Training','Teach Longevity Confidently','30 Live Online Lessons','Practicum and Capstone','Apply Now'],
   ['Teacher training in longevity science, with supervised practice. Apply now.',A_ISS],[SL_TEACH,SL_PRAC,SL_SCI,SL_APPLY],'nesta'),
 A('L05','Courses to Teach Longevity',['Courses to Teach','Longevity'],'courses to teach longevity',
   ['courses to teach longevity','teach longevity course','longevity science course'],
   ['Courses to Teach Longevity','Six Expert-Led Courses','Become a Longevity Instructor','Online, Instructor-Led','Apply Now'],
   ['Six courses that prepare you to teach and advise on longevity. Apply now.',A_ISS],[SL_SIX,SL_TEACH,SL_LIVE,SL_APPLY],'stanford'),
 A('L06','Longevity Coach Certification',['Longevity Coach','Certification'],'longevity coach certification',
   ['longevity coach certification','best longevity coach certification','longevity coaching certification','longevity coach certification online','longevity coach certificate','longevity coach certification course reviews'],
   ['Longevity Professional Pathway','Go Beyond a Coach Certificate','Become a Longevity Instructor','Live, Not Self-Paced','Apply Now'],
   ['Go beyond a self-paced certificate: live training to teach and advise on longevity.',A_ISS],[SL_TEACH,SL_LIVE,SL_SIX,SL_APPLY],'sp'),
 A('L07','Longevity Certification',['Longevity','Certification'],'longevity certification',
   ['longevity certification','longevity certificate','longevity certification course','longevity certificates'],
   ['Longevity Professional Program','Bar-Ilan Akadima Program','Become a Longevity Instructor','Six Courses Plus Practicum','Apply Now'],
   ['A professional certificate in longevity advisory practice, taught live online.',A_ISS],[SL_BAR,SL_SIX,SL_TEACH,SL_APPLY],'eff'),
 A('L08','Longevity Professional Certification',['Longevity Professional','Certification'],'longevity professional certification',
   ['longevity professional certification','longevity practitioner certification','longevity certification for medical professionals'],
   ['For Longevity Professionals','Professional Certificate','Longevity Advisory Practice','Supervised Practicum','Apply Now'],
   ['A professional certificate for those who teach and advise on longevity.',A_SIX],[SL_PRAC,SL_SIX,SL_BAR,SL_APPLY],'hli'),
 A('L09','Certified Longevity Specialist',['Certified Longevity','Specialist'],'certified longevity specialist',
   ['certified longevity specialist','longevity specialist certification','certified longevity advisor','certified longevity practitioner'],
   ['Become a Longevity Specialist','Longevity Advisory Practice','Six Expert-Led Courses','Online, Instructor-Led','Apply Now'],
   ['Specialize in longevity: train to teach and advise, with practicum and capstone.',A_ISS],[SL_TEACH,SL_SIX,SL_PRAC,SL_APPLY],'hli'),
 A('L10','Certified Longevity Coach',['Certified Longevity','Coach'],'certified longevity coach',
   ['certified longevity coach','longevity coaches'],
   ['Longevity Coach? Teach It Too','Become a Longevity Instructor','Six Courses Plus Practicum','Live, Not Self-Paced','Apply Now'],
   ['Take your longevity coaching further: train to teach and advise professionally.',A_ISS],[SL_TEACH,SL_LIVE,SL_SIX,SL_APPLY],'nesta'),
 A('L11','Longevity Coach Training',['Longevity Coach','Training'],'longevity coach training',
   ['longevity coach training','longevity coach course','longevity coaching program','longevity training coach','longevity coach online','longevity coach institute'],
   ['Longevity Instructor Training','30 Live Online Lessons','Six Expert-Led Courses','Practicum and Capstone','Apply Now'],
   ['Live, instructor-led training to teach longevity. Not a self-paced video course.',A_ISS],[SL_LIVE,SL_SIX,SL_TEACH,SL_APPLY],'eff'),
 A('L12','Longevity Coaching Career',['Longevity Coaching','Career'],'longevity coaching',
   ['longevity coaching','longevity coach','what is a longevity coach','the longevity coach'],
   ['Teach Longevity as a Career','Become a Longevity Instructor','Professional Pathway','Online, Instructor-Led','Apply Now'],
   ['Turn your interest in longevity into a teaching and advisory career. Apply now.',A_SIX],[SL_TEACH,SL_SIX,SL_BAR,SL_APPLY],'sp',
   note='Broad terms: phrase match plus career negatives; bid down'),
 A('L13','Longevity Courses Online',['Longevity Courses','Online'],'longevity courses online',
   ['longevity courses','longevity courses online','longevity online course','longevity course','longevity course online','longevity nutrition course'],
   ['Longevity Courses, Live Online','Become a Longevity Instructor','Six Expert-Led Courses','Instructor-Led, Not Self-Paced','Apply Now'],
   ['Six live online longevity courses on a path to teach and advise. Apply now.',A_ISS],[SL_SIX,SL_LIVE,SL_TEACH,SL_APPLY],'stanford'),
 A('L14','Longevity Advisor Training',['Longevity Advisor','Training'],'longevity advisor certification',
   ['longevity advisor certification','longevity advisor course','longevity advisor training'],
   ['Longevity Advisory Practice','Teach and Advise on Longevity','Six Expert-Led Courses','Online, Instructor-Led','Apply Now'],
   ['Professional training to teach and advise on longevity, with practicum and capstone.',A_ISS],[SL_TEACH,SL_SCI,SL_SIX,SL_APPLY],'stanford'),
 A('L15','Biohacking Instructor',['Biohacking','Instructor'],'biohacking instructor',
   ['biohacking instructor','biohacking teaching course','biohacking instructor course'],
   ['Teach Evidence, Not Hype','Become a Longevity Instructor','Beyond Biohacking','Online, Instructor-Led','Apply Now'],
   ['Want to teach biohacking? Learn the evidence and teach longevity professionally.',A_ISS],[SL_TEACH,SL_SCI,SL_LIVE,SL_APPLY],'nesta'),
 A('L16','Biohacking Certification',['Biohacking','Certification'],'biohacking certification',
   ['biohacking certification','certified biohacker','biohacking coach certification'],
   ['Go Beyond Biohacking','Evidence-Based Longevity','Become a Longevity Instructor','Six Courses Plus Practicum','Apply Now'],
   ['An evidence-based alternative to biohacking certificates: teach longevity.',A_ISS],[SL_SCI,SL_TEACH,SL_SIX,SL_APPLY],'nesta'),
 A('L17','Biohacking Course',['Biohacking','Course'],'biohacking course',
   ['biohacking course','biohacking training','biohacking course online'],
   ['Biohacking? Learn the Science','Live Longevity Courses','Become a Longevity Instructor','Online, Instructor-Led','Apply Now'],
   ['Six live courses on the science of longevity, with practicum and capstone.',A_ISS],[SL_SCI,SL_SIX,SL_TEACH,SL_APPLY],'eff'),
 A('L18','Biohacking Coach',['Biohacking','Coach'],'biohacking coach',
   ['biohacking coach','biohacking coach training','biohacking coaching program'],
   ['Biohacking Coach? Go Further','Teach Longevity Professionally','30 Live Online Lessons','Supervised Practicum','Apply Now'],
   ['Coaches into biohacking: train to teach and advise on longevity. Apply now.',A_SIX],[SL_TEACH,SL_LIVE,SL_PRAC,SL_APPLY],'nesta'),
 A('L19','Anti-Aging Certification',['Anti-Aging','Certification'],'anti-aging certification',
   ['anti-aging certification','anti-aging instructor','anti aging coach certification'],
   ['Longevity, Not Anti-Aging Hype','Become a Longevity Instructor','Six Expert-Led Courses','Online, Instructor-Led','Apply Now'],
   ['An evidence-based professional pathway to teach and advise on longevity.',A_ISS],[SL_SCI,SL_TEACH,SL_SIX,SL_APPLY],'hli'),
 A('L20','Competitor Brand Terms',['Competitor','Brand Terms'],'spencer institute longevity coach certification',
   ['spencer institute longevity coach certification','longevity course harvard','harvard longevity course','stanford longevity course','nubioage longevity certification','spencer longevity coach certificate'],
   ['Compare Before You Enroll','Live, Not Self-Paced','Become a Longevity Instructor','Six Courses Plus Practicum','Apply Now'],
   ['Comparing longevity programs? Ours is live, instructor-led, with a practicum.',A_ISS],[SL_LIVE,SL_TEACH,SL_SIX,SL_APPLY],'sp',
   note='Phase 2, after a legal check. No competitor names in ad text'),
]
FORBID=re.compile(r'health|wellness',re.I)
CLAIMS=re.compile(r'accredit|university degree|official university certificate',re.I)
def a1_texts(g):
    t=[g['name'],g['q']]+g['nl']+g['h']+g['d']+[x for s in g['sl'] for x in s]+[k['k'] for k in g['kws']]
    return t
for g in A1:
    for x in g['h']: assert len(x)<=30,(g['n'],x,len(x))
    for x in g['d']: assert len(x)<=90,(g['n'],x,len(x))
    for a,b in g['sl']: assert len(a)<=25 and len(b)<=70,(g['n'],a,b)
    for t in a1_texts(g):
        assert not FORBID.search(t),('FORBIDDEN WORD in Area 1',g['n'],t)
        assert not CLAIMS.search(t),('CLAIM in Area 1',g['n'],t)
assert len(A1)==20
def gstats(g):
    m=[k for k in g['kws'] if k['st']=='m']; paid=[k for k in m if k['cpc']]
    vol=sum(k['vol'] for k in m); pv=sum(k['vol'] for k in paid)
    return dict(vol=vol,wcpc=(sum(k['vol']*k['cpc'] for k in paid)/pv if pv else None),value=sum(k['vol']*k['cpc'] for k in paid),
                nm=len(m),nz=len([k for k in g['kws'] if k['st']=='z']),nnp=len([k for k in g['kws'] if k['st']=='np']))
for g in A1: g.update(gstats(g))
A1_KW=[k for g in A1 for k in g['kws']]
A1_VOL=sum(g['vol'] for g in A1); A1_VAL=sum(g['value'] for g in A1)
_pv=sum(k['vol'] for k in A1_KW if k['st']=='m' and k['cpc'])
A1_WCPC=A1_VAL/_pv if _pv else 0
if __name__=='__main__':
    for g in A1:
        print(g['n'],g['name'],g['vol'],None if g['wcpc'] is None else round(g['wcpc'],2),round(g['value']),g['nm'],g['nz'],g['nnp'],'| lead',kw(g['q']))
    print('A1 total',A1_VOL,round(A1_WCPC,2),round(A1_VAL),len(A1_KW),'kws; measured',sum(1 for k in A1_KW if k['st']=='m'),'zero',sum(1 for k in A1_KW if k['st']=='z'),'np',sum(1 for k in A1_KW if k['st']=='np'))
