# Engineering & Electrical Safety Foundation Memo

**SPEC-NJ-LV-LIGHTING-MASTER-001 · Workstream 9**
Core statement (Spec §9): the pathway is **listed, power-limited, no-premises-wiring modification** — **NOT** "low voltage is harmless."
Required final statement (Spec §13): **"This proposal is not based on voltage alone."**
Source: `research-memos/B-nec-osha-safety.md`.

---

## 1. The engineering basis (why this is a power-limited argument, not a voltage argument)

The safety case rests on a **stack of engineered conditions**, each independently citable:

1. **Listed Class 2 power supply** — energy- and current-limited per NEC Ch. 9 Tables 11(A)/(B): ≤**100 VA** at ≤30V, and ≤**5 mA** above 30V. The listing *enforces* these limits. [Reliable secondary]
2. **Article 411 voltage ceiling** — ≤**30V dry**, ≤**15V AC / 30V DC wet-contact**. Landscape systems (12V/24V) sit at/below these. [Reliable secondary]
3. **GFCI on the 120V receptacle** — shock protection at the line-side interface (the cord-and-plug). [Primary]
4. **Below the recognized shock boundary** — OSHA treats **≥50V** as hazardous (120 mA through 500Ω at 60V); IEC 61140 sets extra-low-voltage at ≤50V AC. 12V/24V is well inside ELV. [Primary OSHA; Reliable secondary IEC]
5. **Below let-go current** — AC let-go threshold ≈**10 mA**; Class 2 caps current at ≤5 mA (>30V), below let-go. [Reliable secondary]

## 2. Why "not based on voltage alone" is literally true

Low voltage **does not** by itself make a system safe. A 12V system draws **high current** for a given wattage (P = VI), so undersized cable or an overloaded transformer can overheat **even at 12V**. The protection comes from the **power limitation + listing + installation discipline**, which is exactly why the policy is conditioned, not voltage-gated.

## 3. Failure-mode table (real secondary-side fire/shock mechanisms)

| Failure mode | Mechanism | Pathway control |
|---|---|---|
| **Overloaded transformer** | Fixture load exceeds rating → overheating | Condition: transformer not overloaded; manufacturer load tables followed |
| **Undersized / over-long cable** | High current × resistance → heat, voltage drop | Condition: wire size / voltage-drop calculated or per manufacturer tables |
| **Poor connections** | Corroded/loose/non-listed direct-burial connectors → high-resistance hot spots | Condition: outdoor-rated cable + manufacturer-approved/listed connectors |
| **Insufficient combustible clearance** | Fixtures/transformers near mulch/siding/foliage | Condition: combustible-clearance instructions followed |
| **Non-Class-2 / unlisted source** | No energy limit → fire/shock energy available | Condition: listed Class 2 / power-limited supply only |
| **Line-side plug/receptacle defect** | Shock at 120V interface (cf. CPSC Sterno recall #20-123) | Condition: existing GFCI receptacle + mandatory stop-work referral to EC |

## 4. Controls table (condition → hazard addressed)

| Condition | Shock | Fire | Wet-location |
|---|---|---|---|
| Listed Class 2 supply | ✓ (≤5 mA) | ✓ (≤100 VA) | — |
| ≤30V / ≤15V wet (Art. 411) | ✓ | — | ✓ |
| Existing GFCI receptacle | ✓ (line side) | — | ✓ |
| Outdoor-rated cable/connectors | ✓ | ✓ | ✓ |
| Load / voltage-drop discipline | — | ✓ | — |
| Combustible clearance | — | ✓ | — |
| Pool/spa/fountain exclusion (Art. 680) | ✓ | — | ✓ |
| Stop-work referral for line-side defects | ✓ | ✓ | ✓ |

## 5. Why pools/spas/fountains/docks are excluded

[Reliable secondary] Article 680 is a distinct, **stricter** regime (bonding, clearances, pool-listed transformers, SPGFCI). Article 411 itself bars ordinary low-voltage landscape lighting within **10 ft** of pool/spa/fountain water except under the stricter 680 conditions. The wet-contact and bonding hazards in that zone are materially different → **carve out** to keep the pathway clean and defensible.

## 6. Prohibited overclaims (engineering)

- ❌ "12V can't shock / can't start a fire." (False — high current, bad connections, overload.)
- ❌ "Class 2 / GFCI eliminates all risk." (Reduces, not eliminates.)
- ❌ "Listing means an electrician isn't needed for anything." (Listing ≠ licensing.)

## 7. Plain-English policymaker wording

> "These are listed, power-limited lighting systems that plug into an existing outdoor GFCI outlet — like plugging in a floor lamp outdoors. The transformer is a UL-listed Class 2 device that strictly limits both electrical shock and fire energy. The installer never touches your home's 120-volt wiring; if anything on the line side is wrong, the rules require them to stop and call a licensed electrician. The safety comes from the **listing, the power limits, and the installation rules** — not from voltage alone."

## 8. Verification flags

- [ ] Upgrade Class 2 VA/mA limits and Art. 411 limits to primary (2020 NEC) before publication.
- [ ] IEC 61140 / IEC 60479-1 / IEEE Std 80 are paywalled — cited via reputable secondary; note as such.
