# Area 2 expansion: ad groups 11-19, keywords taken only from the existing 190-keyword Semrush US universe (kw.json).
import json
from groups2 import PN, DES, ISS, SIX
_K=json.load(open('kw.json'))
KWU={}
for g in _K['groups']:
    for r in g['kws']: KWU[r['k']]=dict(r,parent=g['n'])
def X(n,name,nl,q,kws,h,d,comp,path='certificate'):
    for k in kws: assert k in KWU,('not in 190 universe',k)
    rows=[KWU[k] for k in kws]
    paid=[r for r in rows if r['cpc']>0]; pv=sum(r['vol'] for r in paid)
    return dict(n=n,name=name,nl=nl,q=q,path=path,h=h,d=d,comp=comp,kws=rows,vol=sum(r['vol'] for r in rows),
                wcpc=round(sum(r['vol']*r['cpc'] for r in paid)/pv,2) if pv else 0,value=round(sum(r['vol']*r['cpc'] for r in paid)),
                parents=sorted({r['parent'] for r in rows}),lead=q)
GX=[
 X('11','Health Coaching Certificate Searches',['Health Coaching','Certificate Searches'],'health coaching certificate',
   ['health coaching certificate','health coaching certification','health coach certificate','certificate in health coaching','health coach certifications','health coaching certifications'],
   ['Health Coaching Certificate?','Add a Longevity Specialty','Professional Certificate','Online, Instructor-Led','Apply Now'],
   ['A professional certificate that adds longevity to your health coaching.',PN,DES,ISS],'duke'),
 X('12','Best Health Coach Certification Searches',['Best Health Coach','Certification Searches'],'best health coach certification',
   ['best health coach certification','best health coach certification programs','what is the best health coach certification','top health coach certification','most respected health coach certification','best health coach certifications'],
   ['Comparing Coach Programs?','Instructor-Led, Not Self-Paced','Six Courses Plus Practicum','Longevity Advisory Practice','Apply Now'],
   ['Comparing programs? Live, instructor-led longevity training with a practicum.',PN,DES,ISS],'mayo'),
 X('13','Health Coach Certification Cost Searches',['Coach Certification','Cost Searches'],'health coach certification cost',
   ['health coach certification cost','how much does health coach certification cost','affordable health coach certification','wellness coach certification cost','how much is a health coach certification','is a health coach certification worth it','health coaching certification cost'],
   ['Weighing Program Options?','See What the Program Includes','Six Courses Plus Practicum','Online, Instructor-Led','Apply Now'],
   ['See what is included: six courses, 30 live lessons, a practicum and a capstone.',PN,DES,ISS],'eff'),
 X('14','Become a Certified Health Coach Searches',['Become a Certified','Health Coach Searches'],'how to become a certified health coach',
   ['how to become a certified health coach','how do i become a certified health coach','how do you become a certified health coach','how to become certified health coach','become a certified health coach','how to become health coach certified','how to get a health coach certification','how to get health coach certification'],
   ['Coaching Career? Go Further','Add a Longevity Specialty','Longevity Advisory Practice','Online, Instructor-Led','Apply Now'],
   ['Building a coaching career? Add longevity and lifelong wellbeing advisory skills.',PN,DES,ISS],'duke'),
 X('15','Wellness Coaching Certification Searches',['Wellness Coaching','Certification Searches'],'wellness coaching certification',
   ['wellness coaching certification','certified wellness coach certification','wellness coach certificate','wellness coaching certificate','wellness coach certifications'],
   ['Wellness Coaching, Specialized','Longevity Advisory Training','Six Expert-Led Courses','Supervised Practicum','Apply Now'],
   ['Specialize your wellness coaching in longevity and lifelong wellbeing. Apply now.',PN,DES,ISS],'hms'),
 X('16','Health Coach Certification Programs Searches',['Coach Certification','Program Searches'],'health coach certification programs',
   ['health coach certification programs','health coaching certification programs','health coach certificate programs','certified health coach programs','health coach certification program','health coaching certificate programs'],
   ['A Program, Not a Video Course','30 Live Online Lessons','Six Courses Plus Practicum','Longevity Advisory Practice','Apply Now'],
   ['A live program: six courses, 30 lessons of 90 minutes, a practicum and a capstone.',PN,DES,ISS],'mayo'),
 X('17','Online Wellness Coach Certification Searches',['Online Wellness Coach','Certification Searches'],'wellness coach certification online',
   ['wellness coach certification online','health and wellness coach certification online','online wellness coach certification','online health and wellness coach certification'],
   ['Live Online, Instructor-Led','Longevity Advisory Training','Six Expert-Led Courses','Supervised Practicum','Apply Now'],
   ['Study live online with expert faculty: add a longevity specialty. Apply now.',PN,DES,ISS],'nesta'),
 X('18','Online Nutrition Coach Certification Searches',['Online Nutrition Coach','Certification Searches'],'nutrition coach certification online',
   ['nutrition coach certification online','online nutrition coach certification','nutrition coach certification programs','nutrition coaching certification programs','nutrition coach certification program'],
   ['Food as Medicine Course','Nutrition for Lifelong Health','Live Online Lessons','Six Courses Plus Practicum','Apply Now'],
   ['Food as Medicine is one of six live online courses in the program. Apply now.',PN,DES,ISS],'eff','food-as-medicine'),
 X('19','Specialty Health Coach Searches',['Specialty Health','Coach Searches'],"women's health coach certification",
   ["women's health coach certification",'natural health coach certification','behavioral health coach certification','gut health coach certification','brain health coaching certification course','diabetes health coach certification'],
   ['Add a Longevity Specialty','Longevity Advisory Practice','Six Expert-Led Courses','Online, Instructor-Led','Apply Now'],
   ['Add a longevity and lifelong wellbeing specialty to your coaching niche.',PN,DES,ISS],'hli'),
]
for g in GX:
    for x in g['h']: assert len(x)<=30,(g['n'],x,len(x))
    for x in g['d']: assert len(x)<=90,(g['n'],x,len(x))
if __name__=='__main__':
    for g in GX: print(g['n'],g['name'],len(g['kws']),g['vol'],g['wcpc'],g['value'],g['parents'],KWU[g['q']]['vol'],KWU[g['q']]['cpc'])
