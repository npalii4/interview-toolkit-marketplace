# Candidate Assessment

A company-agnostic plugin for assessing candidates with competency-based interviewing (CBI), the CARE question model (Context, Action, Role, Effect) and a 1–4 scoring scale. Works for any hiring company — in-house or agency, named or confidential — and any function.

## How it adapts to a company

Every task starts by establishing a **Company Profile** for the hiring company: what it does, customers and market, size and stage, values, hiring process, EVP and sensitive context. The profile is built from the JD and the user's notes, plus web research when the company is named, and every line is tagged Fact / Inferred / Assumed / Unknown. When the company's values or hiring process are unknown, the plugin uses a labelled default value set and a generic hiring flow instead of inventing them.

## Skills

| Skill | What it does |
|---|---|
| **company-playbook** | Builds or reuses the Company Profile; holds the CBI/CARE method, the 1–4 scale, fairness standards, the default value set and the competency library (currently Planning & Organization with 9 behavioural indicators). Loaded first by every other skill. |
| **jd-context** | Analyses a JD: role snapshot, success outcomes, KO/must/nice requirements, a weighted competency model mapped to the company's values, a CBI question bank with CARE probes, look-fors and red flags. |
| **cv-screener** | Weighted CV-to-JD match % with a KO gate, per-requirement evidence, bands (Shortlist / Consider / Reject) and screening questions. Includes `match_score.py` for exact arithmetic. |
| **candidate-scorecard** | A 1–4 CBI scorecard with role-specific behavioural anchors, CARE evidence fields, a values row, weighted overall score and decision rules. |
| **interview-script** | A timed CBI interview (45 min by default): opening, company pitch from the profile, motivation, 4–5 CARE blocks, values check, candidate questions, close. |
| **interview-evaluation** | Scores a transcript (or a recording, when a local transcription tool exists) against the scorecard with CARE completeness marks and quoted evidence. |
| **candidate-faq** | Every question candidates are likely to ask (screen to offer), with answers tagged Fact / Confirm / Redirect, a hiring-manager confirm checklist, tricky questions and what candidate questions reveal. |
| **hiring-manager-feedback** | A fixed 3-part HM summary: verdict (Move forward / Reject), rationale on fit, CBI scores for the required skills. |

Typical flow: company profile → jd-context → cv-screener → candidate-scorecard → interview-script (+ candidate-faq) → interview-evaluation → hiring-manager-feedback.

## Notes

- Worked examples use one fictional sales role ("Company X", Business Development Specialist – Poland) as a benchmark for structure and depth only. The companies, people and figures in them are invented.
- If a company has its own competency framework or values, give them to the plugin: they take priority over the library and the default value set.
- Save a Company Profile as a doc to reuse it across roles for the same company.
- Recordings: evaluation needs a transcript. If no local speech-to-text tool (such as Whisper) is available, export the auto-transcript from Zoom, Meet or Teams.
