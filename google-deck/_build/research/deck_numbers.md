# Every number in the deck and its source (v2, built 10 Dec 2026)

Semrush US database, pulled 10 Dec 2026, 11:06–11:13 Israel time (files in /workspace/semrush_pull)
- Slide 2: 4,400 / 2,400 / 1,900 / 1,600 / 1,300 / 880 / 50 / 40 monthly searches, plus their CPC and KD. Source: keyword_overview_bulk_20_terms_US.csv. "520 a month across 18 longevity terms" is the sum of the KMT rows (computed).
- Slide 5: top 20 keyword volumes, CPCs, KD and intent. Source: kmt_*_US.csv. "25,980 searches" and the keyword count are sums of the filtered rows (computed).
- Slide 6: the 18 longevity rows. Source: kmt_longevity_*_US.csv. The $3.77 group CPC and $5.85 account CPC are ESTIMATES = Σ(vol×CPC)/Σvol.
- Slide 7: authority score, organic/paid US traffic and paid keyword counts. Source: competitor_domain_overview_US.csv. Brand-term volume and CPC come from the bulk and KMT files.
- Slide 8: group volume (sum) and weighted CPC (ESTIMATE, formula on slide).
- Slide 9: clicks = budget ÷ $5.85 (ESTIMATE). % of searches = clicks ÷ 25,980. Applications use an ASSUMED 3–6% rate (not data). The $6k split is a $150 floor plus value share (ESTIMATE).
- Slide 10: nbhwc 2,400; lifestyle medicine certification 880 at $1.79; IIN 880; Wellcoaches 720. Source: bulk CSV.
- Mobile ad slides: query US volume and CPC (KMT/bulk), plus group sum and weighted CPC (ESTIMATE).

Public sources
- Slide 4: RN 3,465,400 jobs and $97,550 (bls.gov/ooh/healthcare/registered-nurses.htm); fitness trainers 388,400 and $47,160, +7% (bls.gov/ooh/personal-care-and-service/fitness-trainers-and-instructors.htm); dietitians 86,300 and $76,400, +8% (bls.gov/ooh/healthcare/dietitians-and-nutritionists.htm); 11,490 NBC-HWC, 92% women, 60%+ aged 45–64, 54% master's, 58% self-employed, 22% healthcare orgs, $40/hr median, 36% under $10k, 45% unhappy with pay, 29/8/6% other credentials (nbhwc.org/wp-content/uploads/2026/01/NBHWC-Annual-Survey-Report-2025.pdf).
- Slide 11: $3.14B→$5.56B, 10.3% (grandviewresearch.com/horizon/outlook/digital-health-coaching-market/united-states); $7.47B→$10.76B (researchandmarkets.com/report/united-states-health-coach-market); $7.5T, +8.9%, $10.9T (globalwellnessinstitute.org/industry-research/2026-global-wellness-economy-monitor/); up to 60% (mckinsey.com/.../future-of-wellness-trends-2025); $100/hr (NBHWC PDF); 138+ programs (lifecoachingcertification.net/certifications/nbhwc/).
- Slides 12–15 and 16: program prices, hours and claims. URLs per program in competitors.json.
- Slide 17: 8%, 6%, 54%, 45% and 24% (NBHWC PDF); $3,395–$5,500 (Wellcoaches and Duke pages).

## Update 10 Dec 2026, ~11:30 Israel time: competitor Google Ads data added (deck now 40 slides)
Source: Semrush Advertising Research, US database, desktop, data date 9 Dec 2026 (/workspace/semrush_pull/ads/summary.csv, *_ads.csv, notes.md "Advertising Toolkit pull").
- Slide 8 (new, "07 · Competitor Google Ads spend"): estimated monthly Google Ads spend and paid keyword counts.
  - integrativenutrition.com $929, 16 keywords
  - precisionnutrition.com $1.4K, 39
  - wellcoachesschool.com $62, 5
  - acefitness.org $711, 4
  - nbhwc.org $0, 0 (no paid data)
  - spencerinstitute.com $0, 0 (no paid data)
  - healthcoachinstitute.com $155, 2
  - functionalmedicinecoaching.org $3, 1
  - mindbodygreen.com $1.9K, 11 (mostly supplement ads)
  - lifestylemedicine.org $1.2K, 19 (mostly job-board ads)
  - Core coach schools total $3,260/month = 929 + 1,400 + 711 + 155 + 62 + 3 (ESTIMATE, sum of Semrush estimates)
  - "$6,000 would likely be the largest single bidder" is an ESTIMATE: $6,000 > $3,260; Semrush spend is estimated from paid clicks × CPC.
- Slide 9 (new, "08 · Competitor ad messaging"): verbatim ad headlines and descriptions from the _ads.csv files (IIN, Health Coach Institute, ACE, Precision Nutrition, Wellcoaches). "..." marks text cut off in Semrush.
- Slide 3 (data source): the line "Competitor paid spend and ad copies (Advertising Toolkit paywall)" is replaced with the Advertising Research source.
- Slide 7 (competitors in search): the "not available" note is replaced with a pointer to slide 8.
- Slide 40 (sources): added "Semrush Advertising Research (US desktop, data date 9 Dec 2026)".
- Still not available: Google Keyword Planner (no Google Ads account); no ad data for the keyword "health coach certification" itself.
