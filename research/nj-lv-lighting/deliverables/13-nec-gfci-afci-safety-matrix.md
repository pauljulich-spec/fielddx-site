# NEC / GFCI / AFCI / Product-Listing Safety Matrix

**SPEC-NJ-LV-LIGHTING-MASTER-001 · Workstream 6**
Initial hypothesis (Spec §6 cautions): require an **existing outdoor GFCI-protected receptacle**; leave **AFCI** to existing branch-circuit code compliance and EC jurisdiction.
Source: `research-memos/B-nec-osha-safety.md`. **NJ operative edition: 2020 NEC** (N.J.A.C. 5:23-3.16(a)(1)).

> Distinction (Spec §3): NEC compliance is a **safety-code** issue; it does **not** create licensing permission. This matrix proves layered safety — it does not assert legality.

---

## 1. NJ adopted edition (anchor)

[Primary authority] **N.J.A.C. 5:23-3.16(a)(1)** adopts *"The National Electrical Code (NEC) 2020"* plus TIAs 1–9. **Do not cite 2023/2026-only NEC language as NJ law** (e.g., the 2023 expansion of 210.8 or the 725→722 renumber) without a confirmed future NJ adoption.

## 2. Safety-layer matrix

| Layer | Code / standard | What it does | Side | Who owns it |
|---|---|---|---|---|
| **GFCI on outdoor receptacle** | NEC 210.8(A) "Outdoors"; 210.8(F) outdoor outlets (2020 addition) | Shock protection at the 120V supply point feeding the plug-in transformer | **Line (120V)** | Licensed EC / existing premises wiring |
| **Low-voltage lighting system** | NEC Article 411 | Listed, identified-for-use system; voltage ceiling **30V dry / 15V AC (30V DC) wet-contact**; isolating/Class-2 supply | Secondary (≤30V) | Low-voltage installer (proposed scope) |
| **Power limitation** | NEC Art. 725 + Ch. 9 Tables 11(A)/(B) | Listed **Class 2** = energy- & current-limited (≤100VA ≤30V; ≤5mA >30V) → limits **shock AND fire-initiation energy** | Secondary | Product listing (manufacturer) |
| **AFCI** | NEC 210.12 | Arc-fault protection on specified **interior** 120V branch circuits; **outdoors not in the required list** | **Line (120V branch circuit)** | Licensed EC / panel — **NOT** the low-voltage installer |
| **Pools/spas/fountains** | NEC Article 680 | Distinct, stricter regime (bonding, clearances, pool-listed transformers); Art. 411 bars ordinary LV lighting within 10 ft of water | Excluded zone | Licensed EC — **carved out** |
| **Listing** | UL/ETL/CSA (NRTL) | Third-party verification of construction/markings | Both | Manufacturer/NRTL |

## 3. The four research-question answers (WS6 Q31–36)

- **Q31/32 — GFCI for outdoor receptacles supplying plug-in transformers?** [Primary] Yes — outdoor dwelling receptacles require GFCI under 210.8 (2020). The pathway therefore **requires an existing GFCI receptacle** and treats a non-GFCI/defective receptacle as a **stop-work** trigger.
- **Q33 — When is AFCI required?** [Reliable secondary] On specified **interior** dwelling 120V 15/20A branch circuits (kitchens, bedrooms, living areas, etc.). **Outdoors/garages/bathrooms are not in the required list.**
- **Q34 — Should low-voltage installers verify AFCI?** **No.** AFCI is a 120V branch-circuit/panel matter for the licensed EC. A low-voltage installer must **not** certify branch-circuit compliance (Spec §3). *(This is the AFCI treatment recommendation.)*
- **Q35 — Receptacle defects that trigger stop-work:** see §5 checklist.
- **Q36 — Applicable NEC articles:** 210.8 (GFCI), 411 (low-voltage lighting), 725 + Ch. 9 Tbl 11 (Class 2), 210.12 (AFCI), 680 (pools/spas/fountains), plus the manufacturer-instruction/listing requirements within 411.

## 4. Recommended receptacle-condition wording (for the rule/scope)

> "The system shall connect only to an **existing outdoor receptacle that is GFCI-protected** and suitable for the location. The low-voltage installer shall **not** install, modify, replace, or certify any 120-volt receptacle, branch circuit, GFCI/AFCI device, grounding, or bonding. Any defective, missing, non-GFCI, or questionable receptacle, cover, grounding, or line-voltage condition **requires stop-work and referral to a licensed electrical contractor**."

## 5. Stop-work / EC-referral checklist (line-side)

Stop and refer to a licensed EC if **any** of the following is observed:
- [ ] Receptacle is **not GFCI-protected**, or GFCI fails its test/reset.
- [ ] No outdoor receptacle exists where one is needed (would require a **new receptacle** — EC work).
- [ ] Receptacle/cover is **damaged, missing, painted-over, scorched, or not weather-resistant/in-use rated**.
- [ ] Signs of **prior unpermitted line-voltage work**, open splices, or exposed conductors.
- [ ] Customer wants a **hardwired transformer**, **line-voltage timer/switch/photocell/smart control**, or a **new circuit** → EC work.
- [ ] Any **pool/spa/fountain/dock/wet-niche** proximity → Article 680 / EC work.
- [ ] Grounding/bonding concerns of any kind.

## 6. AFCI treatment recommendation (explicit)

> **Recommendation:** the pathway requires an **existing GFCI** receptacle and is **silent on AFCI as an installer duty**, because AFCI is a 120V branch-circuit requirement owned by the licensed EC and the panel — and outdoor circuits are not on the NEC 210.12 required list. *(Do not claim AFCI is unnecessary in all circumstances — Spec §10.)*

## 7. Verification flags

- [ ] Confirm verbatim **210.8(A)/(F), 411.1/411.3/411.4, 725, Ch. 9 Tbl 11(A)/(B), 680.1, 680.22(B)(6)** against the **2020 NEC** / NFPA free-access (several quotes here are reliable-secondary).
- [ ] Re-confirm NJ's 2020 adoption on DCA's live "Current Construction Codes" page at publication time.
