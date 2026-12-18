# CV-to-JD Scoring Algorithm

## Step 1 — Requirement list

From the JD analysis, list each requirement with:
- `type`: KO, Must, Nice, or Impact (one Impact block is always added)
- `weight`: % of the total (KO items carry 0% weight; they are gates)

Default weight distribution:
- **Must-have block: 70%**, split equally across must-haves unless the JD signals priority (for example "track record of closing" weighs more than "communication skills").
- **Nice-to-have block: 15%**, split equally. If there are no nice-to-haves, move this 15% into must-haves.
- **Impact block: 15%**, made up of three sub-criteria at 5% each:
  - Quantified results (quota %, revenue, deal size, rankings)
  - Career progression and tenure stability (promotions, scope growth; no unexplained churn in under 12 months repeatedly)
  - Relevance of the environment (similar industry, business model, customer type, company stage or scale to the hiring company per the Company Profile)

## Step 2 — Anchors (0–4)

| Score | Meaning |
|---|---|
| 0 | No evidence in the CV |
| 1 | Weak or indirect evidence (adjacent skill, very short exposure, SDR-only where closing is required) |
| 2 | Partial: present but below the required level or duration, or stated without proof |
| 3 | Meets: clearly present at the required level with some proof |
| 4 | Exceeds: above the required level, quantified, recent and repeated |

Examples for "1–2 years full 360 closing role":
- 0: no sales role
- 1: SDR/BDR only, or customer service with upsell
- 2: under 12 months closing, or closing small transactional deals only
- 3: 1–2+ years as AE/BDM owning the full cycle
- 4: 2+ years full cycle with quota attainment ≥ 100% stated, enterprise or C-level deals

Examples for "native Polish + C1 English" (KO): Met if both are stated or clearly evidenced (Polish education + English-language roles); Unclear if English level isn't stated; Not met if Polish isn't native.

## Step 3 — Formula

```
match % = Σ over weighted criteria ( score / 4 × weight )
```

Round to the nearest whole %. Report KO status separately.

## Step 4 — Banding

| Match | Band | Action |
|---|---|---|
| ≥ 75% | Shortlist | Invite to recruiter screen |
| 60–74% | Consider | Screen with targeted CARE questions on the gaps |
| < 60% | Reject | Polite decline; consider for the talent community if values-strong |
| any KO Not met | Reject (KO) | Decline unless the HM explicitly waives |

## Step 5 — Confidence

- **High:** dates, titles and numbers stated for most must-haves.
- **Medium:** titles and responsibilities clear, few numbers.
- **Low:** generic duty lists, missing dates, or an unclear sales motion. Recommend screening before rejecting a Low-confidence 55–65%.

## Script input format

`scripts/match_score.py` expects JSON on stdin or a file path:

```json
{
  "candidate": "Candidate A",
  "criteria": [
    {"name": "Native Polish", "type": "KO", "status": "Met"},
    {"name": "360 closing 1-2 yrs", "type": "Must", "weight": 20, "score": 3},
    {"name": "Quantified results", "type": "Impact", "weight": 5, "score": 2}
  ]
}
```

Weights for non-KO criteria must sum to 100. The script validates this, computes the %, applies the band and the KO override, and prints a summary.
