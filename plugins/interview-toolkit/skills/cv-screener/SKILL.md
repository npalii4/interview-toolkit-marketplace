---
name: cv-screener
description: Screens one or more CVs against a job description for any company using a transparent weighted algorithm and returns a % match for each candidate, with knock-out checks, a per-requirement breakdown with CV evidence, strengths, gaps, a recommendation (Shortlist / Consider / Reject) and tailored CARE questions for the screening call. Use when the user uploads or pastes a CV or resume, asks "does this candidate fit", "how well does this CV match", "score/rank these CVs", or wants a match percentage.
---

# CV Screener

Parse a JD and a CV, compare them requirement by requirement, and calculate a reproducible % match.

## Before starting

1. Load **company-playbook** (fairness rules in the house standards; the Company Profile helps judge relevance of a candidate's environment).
2. Get the JD analysis. Reuse a **jd-context** output from the conversation if one exists; otherwise build the requirements matrix with the jd-context method (requirements, KO/Must/Nice types, CV evidence) before scoring.
3. Read the CV(s). For PDF or DOCX files, extract the text with the relevant file skill or tooling. Read `references/scoring-algorithm.md`.
4. Read `references/example-screening-bds.md` (worked example on the fictional `example-cv-anonymised.md`) as the quality benchmark, especially the knock-out override.

## Algorithm (summary — full rules in the reference)

1. **Extract** structured CV data: titles and dates, employers and industries, function-specific signals (for sales: closing vs. SDR, quota and attainment, deal sizes, buyer seniority; for other functions: the equivalent scope and impact metrics), tools, languages, location, education, achievements.
2. **Knock-out gate.** Check each KO requirement: Met / Not met / Unclear. Any *Not met* → recommendation **Reject (KO)** regardless of %. *Unclear* → flag it for the screening call; don't fail it.
3. **Score each requirement** 0–4 against the CV evidence using the anchors in the reference (0 = no evidence, 4 = exceeds).
4. **Weight**: Must-haves share 70%, Nice-to-haves 15%, Achievements/impact evidence 15% (quantified results, progression, awards). Split category weight across requirements proportionally to their importance in the JD (equal by default).
5. **Calculate** match % = Σ(score/4 × weight). Run `scripts/match_score.py` with a JSON of the scores to keep the arithmetic exact.
6. **Band**: ≥ 75% *Shortlist* · 60–74% *Consider* (screen to validate gaps) · < 60% *Reject*. A KO failure overrides the band.
7. **Confidence**: High / Medium / Low depending on how explicit the CV is. A CV without numbers lowers confidence, not just the score.

## Output per candidate

1. **Header:** Name (or Candidate A) · Match **XX%** · Band · Confidence · KO status
2. **Breakdown table:** Requirement | Type | Weight | Score 0–4 | CV evidence (quote or paraphrase) | Gap/risk
3. **Top 3 strengths** and **top 3 gaps/risks**
4. **Screening-call CARE questions** — 3–5 questions targeting the gaps and unclear items, each with C/A/R/E probes
5. **One-line recommendation**

For several CVs, start with a ranking table (Rank | Candidate | Match % | Band | KO | Key reason), then the individual breakdowns. For more than about 5 CVs, offer to put the ranking in a sheet.

## Rules

- Score only what the CV says. Don't credit assumed skills. Note "not stated" instead.
- Equivalent titles count (for example Account Executive ≈ BDM ≈ Sales Executive with closing). SDR/BDR-only experience doesn't meet a "360 closing" must-have; score it 1–2 and flag it.
- Ignore and never mention photo, age, gender, marital status, nationality or similar. Language and location are assessed only as stated JD requirements.
- Flag overlapping or unexplained dates and repeated tenures under 12 months as questions for the screening call, not automatic negatives.
- **Anonymisation:** when the user asks for an anonymised version, or when a CV is saved as an example, template or anything shared beyond the hiring team, remove the name, phone, email, social/LinkedIn links, photo, exact address/city, date of birth, and names of universities, trainers and referees. Replace employer names with descriptors ("Company A — logistics-tracking SaaS"), generalise named partners or clients that could identify the person, and keep the dates, titles, metrics and skills.
- The % is a screening aid, not a hiring decision. Say so once, briefly, when presenting a borderline result.
