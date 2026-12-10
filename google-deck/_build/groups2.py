PN = "Professional Certificate in Longevity and Lifelong Wellbeing Advisory Practice."
ISS = "Issued through Bar-Ilan Akadima and Health 360, in partnership with eTeacher."
DES = "Train to become a Certified Longevity and Lifelong Wellbeing Advisor."
SIX = "Six courses, a supervised practicum and a capstone. Online, instructor-led."
COMP = {
 'iin':("Institute for Integrative Nutrition","https://www.integrativenutrition.com › health-coach-training","The Health Coach Training Program","432 clock hours. Online, self-paced modules over six or 12 months."),
 'pn':("Precision Nutrition","https://www.precisionnutrition.com › level-1","PN Level 1 Nutrition Coaching Certification","Self-paced nutrition coaching certification for health, fitness and wellness professionals."),
 'wc':("Wellcoaches","https://www.wellcoachesschool.com › health-coach","Become a Health and Wellness Coach","Core Coach Training: 18 live lessons in a 9-week virtual cohort, then mentoring and certification."),
 'ace':("ACE","https://www.acefitness.org › health-coach","ACE Health Coach Certification","Self-study program and exam for fitness and health professionals."),
 'nbhwc':("NBHWC","https://nbhwc.org › find-an-approved-training-program","NBHWC Approved Training Program Directory","Programs that meet NBHWC standards for health and wellness coach training."),
 'nasm':("NASM","https://www.nasm.org › certified-wellness-coach","NASM Certified Wellness Coach (CWC)","Self-paced whole-person wellness certification across movement, nutrition, recovery and sleep."),
 'duke':("Duke Health & Well-Being","https://dhwprograms.dukehealth.org › coach-training","Duke Health & Well-Being Coach Training","Live virtual or blended coach training from Duke Health & Well-Being."),
 'sp':("Spencer Institute","https://spencerinstitute.com › longevity-coach-certification","Longevity Coach Certification","100% online and self-paced. About 20 hours of study."),
 'fmca':("Functional Medicine Coaching Academy","https://functionalmedicinecoaching.org › health-coach-certification","Become a Functional Medicine Certified Health Coach","12-month or 6-month accelerated program with live coaching labs."),
}
G = [
 dict(n="01",q="health coach certification",path="certificate",
  h=["Health Coach Certification?","Add a Longevity Specialty","Online, Instructor-Led","Six Courses Plus Practicum","Apply Now"],
  d=["Go beyond general health coaching. Train as a longevity and wellbeing advisor.", PN, DES, ISS], comp='iin'),
 dict(n="02",q="certified health coach",path="certificate",
  h=["Certified Health Coach?","Earn a Longevity Credential","Become a Longevity Advisor","Online, Instructor-Led","Apply Now"],
  d=[DES, PN, SIX, ISS], comp='nbhwc'),
 dict(n="03",q="wellness coach certification",path="certificate",
  h=["Wellness Coach? Go Further","Longevity Advisor Training","Six Expert-Led Courses","Online, Instructor-Led","Apply Now"],
  d=["Wellness professionals: add longevity and lifelong wellbeing advisory work.", PN, DES, ISS], comp='nasm'),
 dict(n="04",q="health and wellness coach certification",path="certificate",
  h=["Health and Wellness Coaches","Specialize in Longevity","Become a Longevity Advisor","Supervised Practicum","Apply Now"],
  d=["Specialize your health and wellness coaching in longevity. Apply for the next cohort.", PN, SIX, ISS], comp='wc'),
 dict(n="05",q="nutrition coach certification",path="food-as-medicine",
  h=["Food as Medicine Course","Nutrition for Lifelong Health","Longevity Advisor Training","For Dietitians and Coaches","Apply Now"],
  d=["Food as Medicine is one of six courses in the certificate. Evidence-based nutrition.", PN, DES, ISS], comp='pn'),
 dict(n="06",q="health coach training",path="certificate",
  h=["Longevity Advisor Training","Instructor-Led, Online","Six Courses Plus Practicum","Practicum and Capstone","Apply Now"],
  d=["Professional training in longevity advisory practice, with a practicum and capstone.", PN, DES, ISS], comp='duke'),
 dict(n="07",q="nurse health coach certification",path="nurses",
  h=["Nurses: Add Longevity Skills","Non-Clinical Advisory Role","Become a Longevity Advisor","Online, Instructor-Led","Apply Now"],
  d=["For nurses who want a non-clinical longevity and wellbeing advisory credential.", PN, DES, ISS], comp='wc'),
 dict(n="08",q="longevity coach certification",path="certificate",
  h=["Become a Longevity Advisor","Evidence, Not Biohacking","Six Expert-Led Courses","Online, Instructor-Led","Apply Now"],
  d=["The science of longevity, taught by expert faculty. Not a self-paced quick course.", PN, DES, ISS], comp='sp'),
 dict(n="09",q="sleep coach certification",path="sleep-stress",
  h=["Sleep, Stress, Healthy Aging","Longevity Advisor Training","Six Expert-Led Courses","Online, Instructor-Led","Apply Now"],
  d=["Sleep, Stress, and Healthy Aging is one of six courses in the certificate. Apply now.", PN, DES, ISS], comp='pn'),
 dict(n="10",q="health coach certification online",path="online",
  h=["Instructor-Led, Not Self-Paced","Online Longevity Training","Become a Longevity Advisor","Supervised Practicum","Apply Now"],
  d=["Study online with expert faculty, a supervised practicum and a capstone. Apply now.", PN, DES, ISS], comp='fmca'),
]
for g in G:
  for x in g['h']: assert len(x)<=30,(x,len(x))
  for x in g['d']: assert len(x)<=90,(x,len(x))
print('ok')
