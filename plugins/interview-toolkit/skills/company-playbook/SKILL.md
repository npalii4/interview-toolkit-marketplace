---
name: company-playbook
description: Shared context for every candidate-assessment task and the primary skill of this plugin, for any hiring company. Builds or loads the Company Profile (what the company does, market, numbers, values, hiring process, EVP), and covers the CBI interview approach, the CARE question model (Context, Action, Role, Effect), the competency library with behavioural indicators (e.g. Planning & Organization), the default value set, the 1–4 scoring scale and the house standards for fair, evidence-based assessment. Read it before any other skill in this plugin (JD context, CV screener, scorecard, interview script, candidate FAQ, evaluation, hiring-manager feedback), and whenever the user asks for a company profile, what a hiring company values or how it hires, or how CBI/CARE works.
---

# Company Playbook

The shared foundation for every skill in the plugin. Load it first, then the task skill. The plugin is company-agnostic: everything company-specific comes from the **Company Profile** for the hiring company in question, and every output must be consistent with that profile and with the standards below.

## What to load

- `references/company-profile-template.md` — the fields of a Company Profile and how to fill them. Load at the start of any task for a company that has no profile in the conversation yet.
- `references/default-values.md` — a default value set (Trust, Excellence, Collaboration, Commitment, Care) as observable behaviours with CARE probes. Use it only when the company's own values are unknown; when they are known, use this file as the model for translating them into behaviours.
- `references/cbi-care-method.md` — the CBI approach, the CARE model, the 1–4 scale, probing technique and evidence rules. Load for every skill except pure company Q&A.
- `references/competency-library.md` — competencies with behavioural indicators (currently Planning & Organization), plus 1–4 anchors, CARE questions, look-fors and red flags. Load whenever competencies are defined, scored or asked about. **When a role's competency matches a library entry, use its name and indicators.** If the hiring company supplies its own competency framework, it takes priority over the library.

## Step 0 — Establish the Company Profile

Before any company-dependent output (JD analysis, pitch, FAQ, values scoring), make sure there is a Company Profile for the hiring company:

1. **Reuse** a profile already in the conversation, or one the user pastes or points to (a doc, a file, a Notion or Drive page).
2. **Otherwise build one** with the template in `company-profile-template.md`:
   - Take what the user and the JD already say.
   - If the company is named and web search is available, research its careers site, "About" page, culture/values page, published hiring process and public reviews. Cite sources and the date researched.
   - If the company is confidential or unnamed (common for agency searches), work from the JD and user notes only, and refer to it as "the company" or the name the user gives.
3. **Mark every field** as `[Fact]` (sourced), `[Inferred]` or `[Unknown]`. Never fill a gap with invented figures.
4. **Values:** use the company's own published values. If none are known, use the default set in `default-values.md` and label it "default value set" in every output, so nobody mistakes it for the company's own.
5. **Hiring process:** use the company's published or user-stated process. If unknown, assume the generic flow below and mark it `[Assumed]`.
6. Show the profile briefly (a compact table) the first time it's built, then move on to the task. If the user will reuse it across roles, offer once to save it as a doc.

Ask only for what blocks the task. Missing values or process are not blockers: use the defaults and label them.

## Generic hiring flow (used when the company's own is unknown)

1. Recruiter screen (30–45 min): background, motivation, logistics, knock-outs.
2. Optional test assignment resembling real work in the role.
3. Competency-based interview (45–90 min): key competencies and values via CARE examples.
4. Hiring-manager interview: role vision, ways of working, team fit.
5. Decision, references (if used), offer.

## House standards for every assessment

1. **Evidence over impression.** Score only what the candidate actually said or what the CV actually shows. Quote or paraphrase the evidence next to every score.
2. **Past behaviour predicts future behaviour.** Prefer real, specific examples ("Tell me about a time…") to hypotheticals ("What would you do…").
3. **"I" not "we".** Separate the candidate's personal role from the team's achievement. That is the R in CARE.
4. **Numbers matter.** Look for the metrics that matter for the function: quota attainment, deal size and cycle length for sales; time-to-hire, offer-acceptance and hiring-manager satisfaction for recruiting; delivery, quality and impact metrics for engineering and product. Vague results cap the Effect score.
5. **Same questions, same scale.** Every candidate for a role is asked the same core questions and scored on the same 1–4 anchors.
6. **Fairness.** Never score or comment on age, gender, nationality, ethnicity, family status, health, religion, accent or appearance. Language is assessed only where the JD requires it, and only on clarity and fluency for the role.
7. **Must-haves are gates.** A missing hard requirement stated in the JD (a required language, location, licence or right to work) is flagged as a knock-out regardless of other scores.
8. **AI-read answers.** If a transcript strongly suggests the candidate is reading generated answers (scripted cadence, no follow-through on probes), note it cautiously; never make it the sole reason to reject. Follow the company's own policy if the profile states one.
9. **Write for a busy hiring manager.** Lead with the verdict, then the evidence. Use English unless the user asks otherwise.

## Voice

Professional, warm, direct, data-literate. Candidate-facing text reflects the company's voice from the profile when known; otherwise respectful, transparent about next steps and free of jargon. Internal text is concise and evidence-led.

## Plugin skill map

| Skill | Use for |
|---|---|
| company-playbook | Company Profile + shared method (this skill) |
| jd-context | Analysing a JD: competencies, must-haves, CARE question bank |
| cv-screener | CV-to-JD match % with a weighted breakdown |
| candidate-scorecard | Building the 1–4 CBI scorecard for a role |
| interview-script | Timed CBI interview script with CARE questions (45 min by default) |
| interview-evaluation | Scoring an interview recording or transcript against the scorecard |
| hiring-manager-feedback | Verdict, rationale and CBI scores for the hiring manager |
| candidate-faq | Questions candidates ask during the process, with answers and a confirm checklist |

Typical flow: company profile → jd-context → cv-screener → candidate-scorecard → interview-script (+ candidate-faq) → interview-evaluation → hiring-manager-feedback. Later skills reuse the outputs of earlier ones if they're in the conversation; if not, regenerate the minimum needed (usually the profile and the JD context) before continuing.
