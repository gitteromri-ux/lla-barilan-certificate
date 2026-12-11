PN = "Professional Certificate in Longevity and Lifelong Wellbeing Advisory Practice."
ISS = "Issued through Bar-Ilan Akadima and Health 360, in partnership with eTeacher."
DES = "Proposed designation: Certified Longevity and Lifelong Wellbeing Advisor."
SIX = "Six courses, a supervised practicum and a capstone. Online, instructor-led."
COMP = {
 'duke':("Duke Health & Well-Being","https://dhwprograms.dukehealth.org › coach-training","Duke Health & Well-Being Coach Training","Live virtual or blended coach training from Duke Health & Well-Being. Full live attendance required."),
 'mayo':("Mayo Clinic School of Continuous Professional Development","https://ce.mayo.edu › health-and-wellness-coach-training-program","Health and Wellness Coach Training Program","Online, synchronous and asynchronous. 12 weeks including a five-day virtual intensive."),
 'stanford':("Stanford Online","https://online.stanford.edu › foundations-longevity","Foundations of Longevity","30–35 hours online. An overview of the demographic changes underway as life expectancy rises."),
 'hms':("Harvard Medical School Executive Education","https://execonline.hms.harvard.edu › building-a-life-of-wellness","Happiness and Health Span Program","6 weeks, online, 4–6 hours per week."),
 'sp':("Spencer Institute","https://spencerinstitute.com › longevity-coach-certification","Longevity Coach Certification","100% online and self-paced. About 20 hours of study."),
 'nesta':("NESTA","https://store.nestacertified.com › longevity-coach","Certified Longevity Coach Online Course and Exam","Lifestyle protocols, bio-hacking, sleep hygiene, anti-inflammatory nutrition, sauna and cold exposure."),
 'hli':("Human Longevity Institute","https://institute.docmelissa.com › precision-longevity-coach","Precision Longevity Coach Certification","Online 48-hour course: 20 lessons, as little as 3 hours a week over 16 weeks."),
 'eff':("Efficient Coach","https://efficientcoach.com › product › longevity-coach","Certified Longevity Coach Program","100% online. 40–60 hours in total, with weekly live Q&A."),
}
G = [
 dict(n="01",q="health coach certification",path="certificate",
  h=["Health Coaches: Add Longevity","Add a Longevity Specialty","Online, Instructor-Led","Six Courses Plus Practicum","Apply Now"],
  d=["Go beyond general health coaching with longevity and wellbeing advisory training.", PN, DES, ISS], comp='duke'),
 dict(n="02",q="certified health coach",path="certificate",
  h=["Already a Health Coach?","Add a Longevity Specialty","Longevity Advisory Practice","Online, Instructor-Led","Apply Now"],
  d=[DES, PN, SIX, ISS], comp='mayo'),
 dict(n="03",q="wellness coach certification",path="certificate",
  h=["Wellness Coach? Go Further","Longevity Advisory Training","Six Expert-Led Courses","Online, Instructor-Led","Apply Now"],
  d=["Wellness professionals: add longevity and lifelong wellbeing advisory work.", PN, DES, ISS], comp='hms'),
 dict(n="04",q="health and wellness coach certification",path="certificate",
  h=["Health and Wellness Coaches","Specialize in Longevity","Longevity Advisory Practice","Supervised Practicum","Apply Now"],
  d=["Specialize your health and wellness coaching in longevity. Apply now.", PN, SIX, ISS], comp='mayo'),
 dict(n="05",q="nutrition coach certification",path="food-as-medicine",
  h=["Food as Medicine Course","Nutrition for Lifelong Health","Longevity Advisory Training","For Dietitians and Coaches","Apply Now"],
  d=["Food as Medicine is one of six courses in the program. Evidence-based nutrition.", PN, DES, ISS], comp='eff'),
 dict(n="06",q="health coach training",path="certificate",
  h=["Longevity Advisory Training","Instructor-Led, Online","Six Courses Plus Practicum","Practicum and Capstone","Apply Now"],
  d=["Professional training in longevity advisory practice, with a practicum and capstone.", PN, DES, ISS], comp='duke'),
 dict(n="07",q="nurse health coach certification",path="nurses",
  h=["Nurses: Add Longevity Skills","Non-Clinical Advisory Practice","Longevity Advisory Practice","Online, Instructor-Led","Apply Now"],
  d=["For nurses who want non-clinical longevity and wellbeing advisory training. Apply now.", PN, DES, ISS], comp='stanford'),
 dict(n="08",q="longevity coach certification",path="certificate",
  h=["Longevity Advisory Practice","Evidence, Not Biohacking","Six Expert-Led Courses","Online, Instructor-Led","Apply Now"],
  d=["The science of longevity, taught by expert faculty. Not a self-paced quick course.", PN, DES, ISS], comp='sp'),
 dict(n="09",q="sleep coach certification",path="sleep-stress",
  h=["Sleep, Stress, Healthy Aging","Longevity Advisory Training","Six Expert-Led Courses","Online, Instructor-Led","Apply Now"],
  d=["Sleep, Stress, and Healthy Aging is one of six courses in the program. Apply now.", PN, DES, ISS], comp='hli'),
 dict(n="10",q="health coach certification online",path="online",
  h=["Instructor-Led, Not Self-Paced","Online Longevity Training","Longevity Advisory Practice","Supervised Practicum","Apply Now"],
  d=["Study online with expert faculty, a supervised practicum and a capstone. Apply now.", PN, DES, ISS], comp='nesta'),
]
for g in G:
  for x in g['h']: assert len(x)<=30,(x,len(x))
  for x in g['d']: assert len(x)<=90,(x,len(x))
print('ok')
