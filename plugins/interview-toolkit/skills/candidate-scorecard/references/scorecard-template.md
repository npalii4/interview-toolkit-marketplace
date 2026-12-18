# Scorecard Template

```
[COMPANY] — CANDIDATE SCORECARD (CBI · CARE · 1–4)
Role: ______  Team: ______  Location: ______
Stage: ______  Interviewer: ______  Candidate: ______  Date: ______
```

## A. Knock-out checks

| KO requirement | Met / Not met / Unclear | Evidence |
|---|---|---|
| … | | |

## B. Competencies

Repeat this block for each competency:

### [#] [Competency] — weight [x]%
*Definition:* …
*Primary question:* "Tell me about a time…"
*CARE probes:* C … · A … · R … · E …
*Backup question:* …

| Score | Anchor (observable evidence) |
|---|---|
| 1 — Low | … |
| 2 — Below | … |
| 3 — Meets | … |
| 4 — High | … |

| CARE | Evidence noted | ✅ ◐ ❌ |
|---|---|---|
| Context | | |
| Action | | |
| Role | | |
| Effect | | |

**Score:** __ / 4  **Notes:** …

## C. Values alignment — weight [x]%

| Value | Score 1–4 / N/A | Evidence |
|---|---|---|
| [Value 1] | | |
| [Value 2] | | |
| [Value 3] | | |
| … (company values, or the default set: Trust, Excellence, Collaboration, Commitment, Care) | | |
| **Row score** (average, rounded) | | |

## D. Summary

| Competency | Weight | Score | Weighted |
|---|---|---|---|
| … | | | |
| **Overall CBI score** | 100% | | **x.x / 4** |

- Must-have competencies below 3: …
- Strengths: …
- Risks / red flags: …
- Recommendation: Move forward / Borderline (probe at next stage) / Reject
- Probes for the next stage: …

## E. Scoring rules

- Score on evidence only; record the evidence for every score.
- No half-points; when torn, choose the lower score and note why.
- N/A if not assessed. Excluded N/A competencies → re-normalise the weights and flag that coverage is incomplete.
- Decision guide: ≥ 3.0 with no must-have below 3 → Move forward · 2.5–2.9 or one must-have at 2 → Borderline · < 2.5, any must-have at 1, or a KO → Reject.
- Guard against halo, similarity, first-impression, contrast and confidence bias.

## Sheet version (when building a Sheets artifact or xlsx)

Columns: Competency | Must-have? (Y/N) | Weight | Score (1–4, data validation) | Weighted (=Weight*Score) | C | A | R | E | Notes. Overall = SUMPRODUCT(weights, scores)/SUM(weights of non-blank scores). Add a Decision cell with an IF formula implementing the decision guide.
