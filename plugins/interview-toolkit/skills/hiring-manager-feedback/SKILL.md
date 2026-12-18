---
name: hiring-manager-feedback
description: Produces structured, decision-ready feedback on a candidate for any company for the hiring manager, with (1) a hiring verdict of Move forward or Reject, (2) a rationale on the candidate's overall fit for the role, and (3) CBI scores (1–4) for the required skills with brief CARE-based evidence. Use when the user asks for hiring-manager feedback, an HM summary, a candidate debrief, a recommendation, or a submission/write-up after an interview, CV screen or evaluation.
---

# Hiring Manager Feedback

## Before starting

1. Load **company-playbook** (decision guide and voice).
2. Gather the inputs, in order of preference: an **interview-evaluation** output → a filled **candidate-scorecard** → interviewer notes or a transcript (run the interview-evaluation method first) → CV screener output only (label it clearly as a *CV-stage* recommendation).
3. If the required skills aren't defined, take them from the jd-context competency model. Use the library (or company framework) competency names from the playbook's `competency-library.md` in the scores table wherever they apply.

## Format (fixed — keep all three sections, in this order)

```
CANDIDATE FEEDBACK — [Candidate] · [Role] · [Stage] · [Date]
Prepared by: [Recruiter]

1. HIRING VERDICT: ✅ MOVE FORWARD  /  ❌ REJECT
   Overall CBI score: x.x / 4  ·  Confidence: High/Medium/Low
   [One sentence: the decisive reason.]

2. RATIONALE — OVERALL FIT
   [4–6 sentences or 3–5 bullets: fit against the role's must-haves and success
   outcomes; strongest evidence; main risks and whether they're coachable;
   values/culture alignment; motivation. For Move forward: what to probe at the
   next stage. For Reject: the specific gap versus the requirement.]

3. CBI SCORES — REQUIRED SKILLS
   | Required skill | Score (1–4) | Evidence (CARE, 1 line) |
   |---|---|---|
   | … | 3 | C: … · A: … · R: … · E: … (or a concise summary) |
   | Values alignment | 3 | … |
   | Weighted overall | x.x | |

   Scale: 1 Low · 2 Below expectations · 3 Meets · 4 High
```

Optional, only if useful or asked: **Next steps** (proposed next stage, interviewers, focus areas) or, for a reject, a two-line **candidate-facing feedback** draft in a warm, respectful tone matching the company's voice.

## Verdict rules

- The verdict is binary: Move forward or Reject. Borderline cases (2.5–2.9, or one must-have at 2) must still get a verdict. Choose Move forward only if the gap is specific, testable at the next stage and plausibly coachable; state the probe. Otherwise Reject.
- Any KO not met → Reject, unless the HM has waived it (say so).
- Any must-have at 1 → Reject.
- Don't overrule the scores silently. If the verdict deviates from the decision guide, give the reason explicitly.

## Style

- Lead with the verdict; the HM should be able to decide from section 1 alone.
- Evidence-based, specific, no superlatives without data. Use the candidate's numbers.
- Neutral and fair: no protected characteristics, no comments on appearance or accent.
- Around 200–350 words for the core three sections.
- Default output: in the reply, ready to paste into the ATS, Slack or email. For a formal shareable write-up, offer a doc.
