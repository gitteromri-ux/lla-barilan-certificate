# Every number in the deck and its source (v3, built 10 Dec 2026, 39 slides)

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

## v3 changes, 10 Dec 2026 (39 slides)
Removed: all competitor monthly Google Ads spend figures, the $3,260 total and the "largest single bidder" claim (slides 3, 7, 8 and sources). No competitor spend appears anywhere in the deck.
Source for the advertiser data that remains: Semrush Advertising Research, US desktop, data date 9 Dec 2026 (/workspace/semrush_pull/ads/*_keywords.csv and *_ads.csv). Used only to show which advertisers appear on an exact term and their verbatim ad copy.
- Slide 7 "Direct competitors": 10 programs from competitors.json (tier = direct): Duke, Mayo, Stanford, Harvard Medical School, Harvard T.H. Chan (in development), Spencer, NESTA, Efficient Coach, Human Longevity Institute, A4M. Prices as of 10 Dec 2026. Brand-search volume and CPC from the bulk CSV. spencerinstitute.com 572 organic visits a month, 0 paid keywords (competitor_domain_overview_US.csv).
- Slide 8 "Cost per click, per search term (1/2)": top 15 terms by US volume across our 10 ad groups, plus "how to become a certified health coach" (210). Volume, CPC, KD from kmt_*_US.csv and the bulk CSV. n/a = Semrush shows no CPC. Advertiser column from ads/*_keywords.csv (only "how to become a certified health coach" has advertisers listed: IIN pos 1 and 5, Health Coach Institute pos 4).
- Slide 9 "Cost per click, per search term (2/2)": the 18 longevity terms (520 US searches a month; weighted CPC $3.77 ESTIMATE = Σ(vol×CPC)/Σvol of terms with a CPC).
- Slide 10 "Ads currently running on our search terms": verbatim ad copy of other advertisers (IIN, Health Coach Institute, ACE, Precision Nutrition, Wellcoaches). Labelled as not direct competitors.
- Slides 15 and 16: 5 direct competitor cards each. Slide 17: price bands from competitors.json (direct only). Slide 18: positioning gaps (NBHWC 2025 survey: 8% nurses, 6% nutrition, 54% master's, 45% unhappy with pay, 24% of employers require a specific credential).
- IIN, Precision Nutrition, Wellcoaches, ACE, Health Coach Institute and FMCA are no longer called competitors. They appear only as "other advertisers on these search terms" and as brand-name searches excluded in phase 2.
- Ad slides 19-38: copy rewritten to approved terms only. Sources slide 39.

## v4 changes, 11 Dec 2026 (43 slides): two strategy areas
Build: _build/render2.py + _build/area2.py (area2.py overrides S_title, S_insight, S_data, S_structure, S_sources and adds S_two, S_a2_demand, S_a2_price, S_a2_groups; kickers renumbered by renum()).
- Slide 2 "01 · The key finding": same bars and numbers; strategy line split into Area 1 (primary scale engine) and Area 2 (direct category capture).
- Slide 3 "02 · Two winning strategy areas" (new): Area 1 = ad groups 01–07, 09, 10: 25,460 searches (= 25,980 − 520, computed), weighted CPC $6.56 ESTIMATE. Area 2 measured = ad group 08 (520) + 90 longevity-course searches = 610, weighted CPC $3.74 ESTIMATE. Audience numbers as slide 5 (BLS, NBHWC).
- Slides 4–19: v3 slides 3–18, unchanged except kicker numbers/area tags; slide 12 (campaign structure) adds an Area column and an Area 1 subtotal row.
- Slide 20 "15 · Area 2 · Demand": rows from kmt_longevity_certification_US.csv, kmt_longevity_coach_US.csv (ad group 08 split: certif/certified → certification, rest → coach/instructor) and kmt_longevity_course_US.csv (longevity courses 30/$3.08/11%, longevity courses online 20/$4.12, longevity online course 20/n/a, longevity course 10/$3.39, longevity nutrition course 10/n/a). 0-volume terms from raw/b1.txt "#0" line and the bulk CSV.
  Not pulled (no number shown): biohacking certification/course/coach/coach certification/training, certified biohacker, biohacking instructor, longevity instructor, longevity teacher, longevity training, longevity science course. See area2_semrush_status.md.
- Slide 21 "16 · Area 2 · Competitive price position": competitor prices from competitors.json (checked 10 Dec 2026). Program facts from site/index.html. No price for our program.
- Slide 22 "17 · Area 2 · Ad groups, bidding and ads": group sums and weighted CPC ESTIMATES; Σ(volume × CPC) of measured Area 2 terms = $1,943/mo ESTIMATE (upper bound). Brand terms 90/$4.14, 30/$4.40, 30/n/a, 10/n/a (bulk + KMT). Ad copy ≤30/≤90 characters, approved terms only.
- Slides 23–42: ad mockups unchanged. Slide 43: sources plus Area 2 line and "pull biohacking terms" step.
