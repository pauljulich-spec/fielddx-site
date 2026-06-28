# Harm-Record Appendix (Hardened)

**SPEC-NJ-LV-LIGHTING-MASTER-001 · Workstream 14**
Rule (Spec §14): **No absolutes. Use searched-null-result wording.**
Source: `research-memos/D-economic-harm-record.md` (CPSC SaferProducts Recall API + OSHA/NIOSH).

> **Standing caveat (mandatory on every use):** The absence of recalls or surfaced incident reports does **NOT** prove safety. CPSC recall silence reflects what has been reported, investigated, and acted upon — not the true population of harms. (Spec §10: do not claim CPSC recall silence proves safety.)

---

## 1. Verified CPSC recalls (primary)

| Recall # | Date | Product | Hazard | Units | Relevance | On-point? |
|---|---|---|---|---|---|---|
| **20-123** | 2020-05-14 | Sterno Home path-light kits (Hampton Bay / Patriot / Paradise) w/ LED power supply | Electric shock — plug blade can stay in the AC outlet when supply is pulled | ~77,000 | Wired low-voltage path lights w/ transformer | **Yes (direct)** |
| **94-002** | 1993-10-14 | **Pay-N-Pak "Deck Lite"** (models 302048/302049) + Builders Square wall-bracket lights | Electric shock — non-weatherproof ballast, ungrounded; rain shorts ballast to metal fixture | 9,300+ | Outdoor deck/wall fixture | **Partial** — see §2 |
| 14-009 | 2013-10-30 | Heath/Zenith motion-activated outdoor lights | Line-voltage fixture recall | — | Tangential (line-voltage wall fixture) | No |
| 01-092 | 2001-02-22 | Brinkmann solar yard light | Fire — lens magnification | — | Tangential (solar) | No |

**Bottom line (approved wording):** *"Across the CPSC recall database, on-point recalls for wired low-voltage landscape/path lighting are few — one direct example (Sterno, 2020) and one historical deck-fixture example (1993). The category is not recall-free; this is a low-but-nonzero documented recall history, not evidence of inherent safety."*

## 2. Pay-N-Pak "Deck Lite" — CONFIRMED, with a crucial honesty note

[Primary authority] **Confirmed** via CPSC release **#94-002 (Oct 14, 1993)**: Pay-N-Pak "Deck Lite Fixtures," models 302048/302049, electric-shock hazard (non-weatherproof, ungrounded ballast). CPSC text: **"No electric shock incidents have been reported."** Pay-N-Pak was out of business; fixtures imported from Sam Hee International (S. Korea).

⚠️ **This closes the spec's T-03/§6.1 Pay-N-Pak gate — but it cuts both ways.** The product is an **outdoor fluorescent LINE-VOLTAGE fixture, not a Class 2 low-voltage system.** Its documented hazard is an **ungrounded line-voltage ballast** — i.e., exactly the *line-side* risk the proposed pathway **keeps with licensed ECs**. So:

- ✅ Use it to show the harm record was **checked and honestly reported** (gate cleared).
- ✅ Use it to reinforce that **line-voltage** outdoor fixtures are where shock risk concentrates → supports reserving line-voltage work to ECs + the GFCI condition.
- ❌ Do **not** cite it as a *low-voltage* harm data point. It is not Class 2.
- **Data note:** the recall API record's `URL` field mislinks to an unrelated hair-dryer recall (known CPSC legacy error). Cite **release #94-002**, not that URL.

## 3. SaferProducts.gov incident search — documented limitation (NOT a zero)

The CPSC **"Reports of Harm"** consumer-incident database is searchable only via the JavaScript web UI (`saferproducts.gov/PublicSearch`); the REST incident endpoints returned HTTP 404. **This run did not query the incident database** — it must be searched manually.

> **This is a search-tooling limitation, not a finding of zero incidents.** Do not state or imply zero incident reports.

**Required manual search (open item, owner: data review):** terms — *landscape lighting, low voltage lighting, path light, landscape transformer, outdoor lighting transformer*; category "Lights & Accessories"; record counts + report numbers + date. Log results in `appendices/source-index-and-open-questions.md`.

## 4. OSHA / NIOSH / BLS — Class 2 (<50V) landscape lighting

[Not identified in sources searched] No dataset isolating fatalities/injuries from **Class 2 / <50V landscape lighting** was located. Verified context only: OSHA's guarding threshold is **50V** and OSHA expressly notes **below 50V is not automatically safe**; NIOSH electrocution surveillance is not broken out by voltage class or application. Treat as a documented gap; a custom BLS CFOI/SOII tabulation could be requested.

## 5. Litigation / Board enforcement records

[Not identified in sources searched] No litigation or Board enforcement record specific to low-voltage landscape lighting was located in this run. **Open item** for counsel (court dockets, OAL decisions, Board disciplinary actions).

## 6. Approved vs. prohibited safety-claim wording

| ✅ Approved | ❌ Prohibited |
|---|---|
| "No responsive incidents were identified in the sources searched as of [date]; search terms logged." | "There are no injuries / the product is safe." |
| "On-point recalls are few; the category is not recall-free." | "CPSC has never recalled these, so they're safe." |
| "Listing + Class 2 power-limitation reduce shock and fire-initiation energy; real hazards remain." | "GFCI/Class 2/UL listing eliminates all risk." |
| "The 1993 deck-fixture recall involved a line-voltage ballast — the line-side risk we reserve to ECs." | "The Pay-N-Pak recall proves low-voltage lighting is dangerous/safe." |

## 7. Search log (this run, 2026-06-28)

CPSC Recall REST API queried with 25+ product terms (landscape light, path light kit, low-voltage, garden/yard/well light, LED power supply, deck light, transformer, solar light, Sterno, Pay-N-Pak, Deck Lite). On-point hits: #20-123, #94-002. Incident DB: API 404 → manual UI search required. OSHA/NIOSH <50V cut: null. Full strings in source memo §7.
