# Ad groups for the professional audience. Display URL is a placeholder.
PN = "Professional Certificate in Longevity and Lifelong Wellbeing Advisory Practice."
ISS = "Issued through Bar-Ilan Akadima and Health 360, in partnership with eTeacher."
DES = "Train to become a Certified Longevity and Lifelong Wellbeing Advisor."
G = [
 dict(n="01",name="Longevity Certification",nl=["Longevity","Certification"],q="longevity certification",path="certificate",
  h=["Longevity Certification","Become a Longevity Advisor","Online, Instructor-Led","Six Courses Plus Practicum","Apply Now"],
  d=[PN, DES, ISS, "Six courses on aging well, a supervised practicum and a capstone. Apply now."],
  comp=("National Board for Health & Wellness Coaching","https://nbhwc.org › certification","Board Certification for Health and Wellness Coaches","Requirements and exam information for national board certification in health and wellness coaching.")),
 dict(n="02",name="Longevity Coach Certification",nl=["Longevity Coach","Certification"],q="longevity coach certification",path="certificate",
  h=["Longevity Coach Certification","Turn Longevity Into a Career","Online, Instructor-Led","Built for Health Pros","Apply Now"],
  d=["Turn longevity science into professional advisory work. Apply for the next cohort.", PN, DES, "Six courses, supervised practicum and capstone. Online and instructor-led."],
  comp=("Precision Nutrition","https://www.precisionnutrition.com › certification","Level 1 Nutrition Coaching Certification","Self-paced nutrition coaching certification for health, fitness and wellness professionals.")),
 dict(n="03",name="Become a Longevity Coach",nl=["Become a","Longevity Coach"],q="how to become a longevity coach",path="certificate",
  h=["Become a Longevity Advisor","Start Your Advisory Practice","Online, Instructor-Led","Six Expert-Led Courses","Apply Now"],
  d=[DES, "Learn the science of longevity and how to apply it with clients. Apply now.", PN, ISS],
  comp=("Institute for Integrative Nutrition","https://www.integrativenutrition.com › programs","Health Coach Training Program","An online health coach training program covering nutrition, coaching skills and business.")),
 dict(n="04",name="Health Coach Certification",nl=["Health Coach","Certification"],q="health coach certification",path="certificate",
  h=["Add Longevity to Your Coaching","Longevity Advisor Training","For Health Coaches","Six Courses Plus Practicum","Apply Now"],
  d=["Already a health coach? Add longevity advisory work to your practice. Apply now.", PN, DES, ISS],
  comp=("ACE","https://www.acefitness.org › health-coach","ACE Health Coach Certification","Certification for professionals who coach clients on lifestyle and behavior change.")),
 dict(n="05",name="Wellness Coach Certification",nl=["Wellness Coach","Certification"],q="wellness coach certification online",path="certificate",
  h=["Wellness Pros: Go Further","Longevity Advisor Training","Online, Instructor-Led","Learn From Expert Faculty","Apply Now"],
  d=["Wellness and fitness professionals: train in longevity advisory practice. Apply now.", PN, DES, ISS],
  comp=("Wellcoaches","https://wellcoachesschool.com › certification","Health and Wellness Coach Certification","Coach training and certification programs for health and wellness professionals.")),
 dict(n="06",name="Nutrition Coach Certification",nl=["Nutrition Coach","Certification"],q="nutrition coach certification",path="food-as-medicine",
  h=["Food as Medicine Course","Nutrition for Lifelong Health","Longevity Advisor Training","For Dietitians and Coaches","Apply Now"],
  d=["Food as Medicine is one of six courses in the certificate. Evidence-based nutrition.", PN, DES, ISS],
  comp=("Precision Nutrition","https://www.precisionnutrition.com › level-1","Become a Certified Nutrition Coach","Online nutrition coaching certification with self-paced lessons and coaching tools.")),
 dict(n="07",name="Healthy Aging Certification",nl=["Healthy Aging","Certification"],q="healthy aging certification",path="certificate",
  h=["Healthy Aging Certificate","The Science of Longevity","Become a Longevity Advisor","Online, Instructor-Led","Apply Now"],
  d=["Learn the science of healthy aging and how to guide clients through it. Apply now.", PN, DES, ISS],
  comp=("Duke Integrative Medicine","https://dukeintegrativemedicine.org › coaching","Integrative Health Coach Professional Training","Professional training for integrative health coaching from Duke Integrative Medicine.")),
 dict(n="08",name="Sleep and Stress",nl=["Sleep and Stress","Coaching"],q="sleep coach certification",path="sleep-stress",
  h=["Sleep, Stress, Healthy Aging","Longevity Advisor Training","Six Expert-Led Courses","Online, Instructor-Led","Apply Now"],
  d=["Sleep, Stress, and Healthy Aging is one of six courses in the certificate. Apply now.", PN, DES, ISS],
  comp=("Spencer Institute","https://spencerinstitute.com › sleep-coach","Sleep Science Coach Certification","Online certification for coaches who want to help clients improve sleep habits.")),
 dict(n="09",name="Wellbeing Certificate",nl=["Wellbeing","Certificate"],q="certificate in wellbeing",path="wellbeing",
  h=["Lifelong Wellbeing Training","Purpose, Meaning, Connection","Become a Longevity Advisor","Online, Instructor-Led","Apply Now"],
  d=["Courses on purpose, emotional wellbeing and social connection. Apply now.", PN, DES, ISS],
  comp=("Wholebeing Institute","https://wholebeinginstitute.com › certificate","Certificate in Wholebeing Positive Psychology","A certificate program in positive psychology for professionals and coaches.")),
 dict(n="10",name="Behavior Change Certification",nl=["Behavior Change","Certification"],q="behavior change certification",path="habits",
  h=["Habits That Shape Health","Behavior Change for Longevity","Become a Longevity Advisor","Online, Instructor-Led","Apply Now"],
  d=["Practical behavior-change tools for professionals. One of six courses. Apply now.", PN, DES, ISS],
  comp=("ACE","https://www.acefitness.org › behavior-change","Behavior Change Specialist Program","A specialist program on the psychology of behavior change for health and fitness pros.")),
]
for g in G:
  for x in g['h']: assert len(x)<=30,(x,len(x))
  for x in g['d']: assert len(x)<=90,(x,len(x))
  assert len(g['h'])>=5
print("lengths ok", len(G))
