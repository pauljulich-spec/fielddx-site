# Research Memo — NJ Low-Voltage Landscape Lighting Policy Project

**Prepared:** 2026-06-28
**Scope:** New Jersey economic/workforce data (landscaping vs. electrical trades) and the product-safety harm record for low-voltage (Class 2, <50V) landscape lighting.
**Confidence labels:** [Primary authority] · [Reliable secondary] · [Qualitative] · [Not identified in sources searched]

> **Standing caveat — read first.** The absence of CPSC recalls or surfaced incident reports for a product category does **NOT** prove the product is safe. CPSC recall silence reflects what has been reported, investigated, and acted upon — not the true population of harms. This memo documents what authoritative databases return as of the search dates below; counsel/data review should re-verify before any figure is used in a filing.

---

## 1. NJ Economic Fact Table

| Metric | NAICS 561730 Landscaping Services | NAICS 238210 Electrical Contractors | Source / Confidence |
|---|---|---|---|
| Establishments (NJ) | **4,734** | **2,641** | CBP 2023 [Primary authority] |
| Paid employees (week of Mar 12) | **21,755** | **25,291** | CBP 2023 [Primary authority] |
| Annual payroll | **$1,219,633,000** ($1.22B) | **$2,079,903,000** ($2.08B) | CBP 2023 [Primary authority] |
| Q1 payroll | $173,547,000 | $489,930,000 | CBP 2023 [Primary authority] |

| Occupation (NJ, statewide) | Employment | Mean hourly | Mean annual | Median annual | Source / Confidence |
|---|---|---|---|---|---|
| 37-3011 Landscaping & Groundskeeping Workers | **30,470** | **$19.88** | **$43,310** | **$41,360** | BLS OEWS May 2025 [Primary authority] |
| 47-2111 Electricians | **13,520** | **$37.14** | **$86,700** | **$77,250** | BLS OEWS May 2025 [Primary authority] |

**Read-across:** NJ has nearly **2× the landscaping establishments** of electrical-contractor establishments (4,734 vs. 2,641), but electrical contractors carry slightly **more payroll employees** (25,291 vs. 21,755) and **~1.7× the total payroll**, reflecting higher per-worker wages. At the occupational level the wage gap is large: NJ landscaping/groundskeeping workers earn a **$43,310 mean annual** wage vs. **$86,700** for electricians — electricians earn roughly **2×**. The OEWS occupational counts (30,470 landscaping workers; 13,520 electricians) differ from the CBP establishment-level employee counts because OEWS counts workers in that occupation **across all industries**, while CBP counts all employees **within** the NAICS industry.

### Source detail — Census County Business Patterns (CBP)
- **Program/table:** U.S. Census Bureau, County Business Patterns, **2023** (most recent release; published 2025). Dataset file `cbp23st.txt`, state-level, FIPS state **34 = New Jersey**, legal-form-of-organization code `"-"` = "All establishments."
- **Variables:** `est` (establishments), `emp` (paid employees, week including Mar 12), `ap` (annual payroll, reported in **$1,000s** — values above already converted to dollars), `qp1` (Q1 payroll, $1,000s).
- **Data-quality flag:** Employment and payroll for both NJ NAICS rows carry noise flag **`G`** (estimate is published; relative standard error 2% to <5%). These are published values, not suppressed.
- **Primary URL (dataset landing):** https://www.census.gov/programs-surveys/cbp/data/datasets.html
- **Direct file used:** https://www2.census.gov/programs-surveys/cbp/datasets/2023/cbp23st.zip
- **CBP program page:** https://www.census.gov/programs-surveys/cbp.html
- **2023 release announcement:** https://www.census.gov/newsroom/press-releases/2025/2023-county-business-patterns.html
- *Note:* The data.census.gov / api.census.gov interactive endpoints required an API key for the queries attempted (see Search Log §8). The figures above were taken from the official downloadable CBP microdata file, which is the same source that backs data.census.gov table `CB2300CBP`.

### Source detail — BLS Occupational Employment & Wage Statistics (OEWS)
- **Program:** BLS Occupational Employment and Wage Statistics (OEWS), **New Jersey statewide**, reference period **May 2025** (BLS API period `A01`, year `2025`, flagged `latest:true`). This is the most recent OEWS release available via the BLS public API as of the search date.
- **Method:** Retrieved via BLS Public Data API v2 (POST). Series IDs:
  - 37-3011 NJ: `OEUS340000000000037301101` (emp), `...104` (mean annual wage), `...113` (median annual wage), `...108` (mean hourly wage)
  - 47-2111 NJ: `OEUS340000000000047211101`/`104`/`113`/`108`
- **Primary URLs:**
  - OEWS tables hub: https://www.bls.gov/oes/tables.htm
  - NJ statewide profile (current): https://www.bls.gov/oes/current/oes_nj.htm
  - Occupation 37-3011 national profile: https://www.bls.gov/oes/current/oes373011.htm
  - BLS Public Data API: https://api.bls.gov/publicAPI/v2/timeseries/data/
- *Note:* bls.gov HTML pages returned 403 to automated fetch; the figures above come from the BLS public JSON API, which serves the same OEWS estimates.

---

## 2. NJ Home Improvement Contractor (HIC) / Deck / Outdoor-Living Registration Count

**[Not identified in sources searched.]** No verified official count of NJ Division of Consumer Affairs **Home Improvement Contractor (HIC)** registrations — overall or filtered to deck / outdoor-living / landscape-lighting contractors — was located in the primary sources searched as of 2026-06-28. NJ requires home-improvement contractors to register under the Contractors' Registration Act (N.J.S.A. 56:8-136 et seq.), administered by the Division of Consumer Affairs / Regulated Business Section, but a published, queryable establishment count by trade was not retrieved.

- Databases/terms that should be checked by counsel: NJ Division of Consumer Affairs Regulated Business Section registration totals; NJ DOL/LWD Labor Market Information; the NJ Consumer Affairs license verification portal (njconsumeraffairs.gov). The CBP NAICS 561730 establishment count (**4,734**) is the closest verified proxy for landscape-services firms but is **not** an HIC-registration count and does not isolate deck/outdoor-living specialists.

---

## 3. Harm-Record Table — CPSC Recalls (verified, primary source)

Source for all rows: **CPSC SaferProducts.gov Recall REST API** (`https://www.saferproducts.gov/RestWebServices/Recall`), queried 2026-06-28. RecallNumber is the CPSC release identifier.

| Recall # | Date | Product | Hazard | Units | Relevance to low-voltage landscape lighting | Confidence |
|---|---|---|---|---|---|---|
| **20123** | 2020-05-14 | Sterno Home path light kits (Hampton Bay, Patriot Lighting, Paradise) with Sterno Home LED power supplies | Electric shock — plug blade can remain in AC outlet when power supply is pulled out | ~77,000 | **Direct** — low-voltage outdoor path-light kits with LED power supply (transformer) | [Primary authority] |
| **94002** (release #94-002) | 1993-10-14 | Builders Square "Wall Bracket Lights" (SKU 9300117) **and Pay-N-Pak "Deck Lite Fixtures"** (models 302048, 302049) | Electric shock — no weatherproof ballast, not grounded; rainwater could short-circuit energized ballast terminals to metal fixture | 9,300 (Builders Square) + unknown (Pay-N-Pak) | **Partial** — outdoor deck/wall fixtures, but **line-voltage fluorescent**, not Class 2 low-voltage | [Primary authority] |
| 14009 | 2013-10-30 | Heath/Zenith motion-activated outdoor lights (replaces standard wall fixture) | (line-voltage fixture recall) | — | **Tangential** — line-voltage wall fixture, not low-voltage landscape | [Primary authority] |
| 13088 | 2013-01-08 | PLATINUM neon-sign power-supply transformers (HEICO) | Fire | — | **Tangential** — sign transformers, not landscape | [Primary authority] |
| 01092 | 2001-02-22 | Brinkmann Endura "Contempra" outdoor **solar** light | Fire — beveled lens can act as magnifying glass | — | **Tangential** — solar yard light, not wired low-voltage | [Primary authority] |

**Bottom line on recalls:** Across the CPSC recall database, **one squarely on-point recall** exists for wired low-voltage landscape/path lighting with a transformer/LED power supply (**Sterno Home, #20123, 2020**), plus a historically relevant deck-fixture recall (**#94-002**, 1993) that is line-voltage fluorescent rather than Class 2. The category is **not recall-free**, but on-point recalls are **few**. This is consistent with a low-but-nonzero documented recall history; it is not evidence of inherent safety (see standing caveat).

---

## 4. Pay-N-Pak "Deck Lite" — CONFIRMED

**Status: CONFIRMED via CPSC primary record.** The "Pay-N-Pak Deck Lite" product was part of a CPSC recall:

- **CPSC release #94-002**, dated **October 14, 1993**. Product: **Pay-N-Pak, Inc. "Deck Lite Fixtures," model numbers 302048 and 302049** (recalled jointly with Builders Square "Wall Bracket Lights," SKU 9300117).
- **Hazard:** Electric shock — the outdoor fixture lacked a weatherproof ballast and was not grounded; rainwater could seep in and short-circuit the energized ballast terminals to the metal fixture.
- **Remedy / context:** Consumers told to disconnect and discard, because **Pay-N-Pak, Inc. was out of business**. Fixtures were imported from Sam Hee International Corp. (South Korea). The CPSC text states **"No electric shock incidents have been reported to Builders Square or to CPSC."**
- **Important technical nuance:** This is an **outdoor fluorescent (line-voltage) deck/wall fixture**, NOT a Class 2 low-voltage (<50V) landscape-lighting product. If the policy argument depends on the product being *low-voltage*, this recall does **not** support that — the documented hazard arises from an ungrounded, non-weatherproof **line-voltage** ballast.
- **Source — CPSC Recall REST API record:** `https://www.saferproducts.gov/RestWebServices/Recall?RecallNumber=94002&format=json` (RecallID 5498) [Primary authority].
- **URL caveat:** The `URL` field inside this API record points to an **unrelated** 1994 hair-dryer recall page (a known CPSC legacy data-linking error). The authoritative record is the recall release text/number above, not that mislinked URL. Counsel should cite release #94-002 and the API record, and may corroborate via the CPSC historical recall archive rather than the broken link.

---

## 5. SaferProducts.gov Incident Reports — Search Log (documented, NOT a zero-incident claim)

- **What was searched:** CPSC SaferProducts.gov public Recall REST API (the only structured public endpoint exposed). The separate **"Reports of Harm" / consumer incident database** at saferproducts.gov is searchable only through the JavaScript web UI (`https://www.saferproducts.gov/PublicSearch`) and is **not** exposed through the REST API attempted (the `/RestWebServices/Complaint` and `/RestWebServices/Incident` endpoints returned HTTP 404 "No HTTP resource was found").
- **Implication:** This memo does **NOT** claim zero incident reports for low-voltage landscape lighting. The structured incident database was **not** queryable by the automated tools available; it must be searched manually via the saferproducts.gov public search UI. Report this as **search-tooling limitation**, not absence of harm.
- **Recommended manual search (for counsel/data review):** saferproducts.gov public search, product terms: *landscape lighting*, *low voltage lighting*, *path light*, *landscape transformer*, *outdoor lighting transformer*; filter by product category "Lights & Accessories"; record result counts and report numbers.

---

## 6. OSHA / NIOSH / BLS Fatality or Injury Data — Class 2 / Low-Voltage (<50V) Landscape Lighting

**[Not identified in sources searched.]** No dataset specifically quantifying fatalities or injuries from **Class 2 / low-voltage (<50V) landscape lighting** was located. This is the expected null result and is documented as such — it is **not** a claim that no such harm has ever occurred.

Context that *was* verified [Reliable secondary]:
- OSHA's electrical guarding threshold is **50 volts** (AC or DC); live parts at/above 50V must be guarded. OSHA explicitly notes voltages **below 50V are not necessarily safe** (high amperage, arcing, broken-skin resistance can still cause injury). https://www.osha.gov/laws-regs/standardinterpretations/2015-09-04 ; https://www.osha.gov/electrical/hazards
- NIOSH electrocution surveillance (historical): electrocution ranked fifth among U.S. occupational fatalities 1980–1995 (6,242 deaths) — **not** broken out by voltage class or by landscape-lighting application. https://stacks.cdc.gov/view/cdc/6385/cdc_6385_DS1.pdf

No OSHA/NIOSH/BLS table reviewed isolates the <50V landscape-lighting use case. Counsel should treat this as a documented gap and, if needed, request a custom BLS CFOI/SOII tabulation.

---

## 7. Search Log / Null Results (databases, exact strings, dates, filters)

All searches performed **2026-06-28**.

**Census CBP**
- `api.census.gov/data/2023/cbp` and `/2022/cbp`, `/2021/cbp` with `get=ESTAB,EMP,PAYANN&for=state:34&NAICS2017=561730|238210` → **blocked: "A valid key must be included"** (HTTP 302→Missing Key). Resolved by downloading official dataset file `cbp23st.zip` and extracting FIPS 34, NAICS 561730 & 238210, lfo `"-"`. **SUCCESS via dataset file.**
- data.census.gov interactive table fetch → returned only page chrome (JS-rendered), no figures.

**BLS OEWS**
- bls.gov HTML pages (`/oes/current/oes_nj.htm`, `/oes/2024/may/oes_nj.htm`, `/oes/current/oes373011.htm`) → **HTTP 403 Access Denied** to automated fetch.
- BLS Public Data API v2 (POST) for NJ series 37-3011 and 47-2111 → **SUCCESS**, returned May 2025 (`A01`/2025) values. Years 2023 and 2024 returned "No Data Available" for these state series IDs; only 2025 (latest) populated.

**CPSC Recall REST API** (`/RestWebServices/Recall?ProductName=<term>&format=json`)
- `landscape light` → 0; `path light kit` → 0; `low-voltage` → 0; `landscape` → 0; `garden light` → 0; `yard light` → 0; `well light` → 0; `lighting kit` → 0; `LED power supply` → 0; `deck light` → 0
- `outdoor light` → ≥1 (Heath/Zenith #14009)
- `Sterno` → 2 (path-light #20123; unrelated butane stove #11070)
- `Deck Lite` → 1 (**#94002** Pay-N-Pak/Builders Square)
- `Pay-N-Pak` → 1 (**#94002**); `Pay N Pak` → 0
- `transformer` → 6 (relevant: HEICO neon #13088, Basler #16711; rest are toy/computer transformers)
- `solar light` → 2 (Brinkmann #01092 fire; B,B&B umbrella #10311); `spotlight` → 3; `string light` → 2

**CPSC Incident / "Reports of Harm" database**
- `/RestWebServices/Complaint` and `/RestWebServices/Incident` → **HTTP 404 / "No HTTP resource was found."** Structured incident endpoint not publicly exposed. Manual web-UI search required (documented in §5). **NULL via API tooling — not a substantive zero.**

**OSHA / NIOSH / BLS fatality (<50V landscape lighting)**
- Web search: *"OSHA NIOSH fatality injury low-voltage Class 2 landscape lighting electrocution under 50 volts"* → returned OSHA 50V-threshold interpretations and NIOSH electrocution surveillance summaries, **none broken out by voltage class or landscape-lighting application.** **NULL for the specific cut.**

**Note on blocked direct fetches:** CPSC.gov and BLS.gov HTML pages returned 403 to automated fetch/curl (edge/WAF). All CPSC recall facts here come from the SaferProducts.gov Recall REST **API** (JSON), and all BLS figures from the BLS public **API** (JSON) — both first-party CPSC/BLS services. These are organization-edge blocks, not policy denials; the underlying data is primary.

---

## 8. Confidence Summary

| Item | Finding | Confidence |
|---|---|---|
| NJ 561730 establishments/emp/payroll (CBP 2023) | 4,734 / 21,755 / $1.22B | [Primary authority] |
| NJ 238210 establishments/emp/payroll (CBP 2023) | 2,641 / 25,291 / $2.08B | [Primary authority] |
| NJ 37-3011 OEWS (May 2025) | 30,470 emp; $43,310 mean | [Primary authority] |
| NJ 47-2111 OEWS (May 2025) | 13,520 emp; $86,700 mean | [Primary authority] |
| NJ HIC / deck / outdoor-living registration count | Not identified in sources searched | [Not identified] |
| Sterno path-light recall #20123 (2020) | Confirmed, ~77,000 units, shock | [Primary authority] |
| Pay-N-Pak "Deck Lite" recall #94-002 (1993) | Confirmed; line-voltage fluorescent, shock; "no incidents reported" | [Primary authority] |
| On-point CPSC recalls for Class 2 (<50V) landscape lighting | Few; one direct (Sterno), category not recall-free | [Primary authority] |
| SaferProducts incident reports | Not queryable via API; manual UI search needed | [Not identified — tooling limitation] |
| OSHA/NIOSH/BLS <50V landscape-lighting fatality data | Not identified in sources searched | [Not identified] |

*Counsel/data review should independently re-verify every figure and recall number before use.*
