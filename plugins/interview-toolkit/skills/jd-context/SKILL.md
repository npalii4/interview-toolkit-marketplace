---
name: jd-context
description: Analyses a job description for any company and turns it into assessment context, covering role summary, success outcomes, must-have versus nice-to-have requirements, knock-out criteria, 5–7 weighted competencies mapped to the company's values, and a CBI question bank where every question has CARE probes (Context, Action, Role, Effect) plus look-fors and red flags. Use when the user shares a JD or role brief and asks to analyse it, break it down, extract competencies, or prepare interview or screening questions, and before the CV screener, scorecard or interview script if no JD analysis exists yet.
---

# JD Context

Turn a job description into the structured context every other assessment skill depends on.

## Before starting

1. Load the **company-playbook** skill and establish the Company Profile (Step 0). Read `cbi-care-method.md` and `competency-library.md`; read `default-values.md` if the company's values are unknown, or as the model for turning its values into behaviours.
2. Get the JD text. If the user gives a URL, fetch it. If the user names a role without a JD, ask for it.
3. Read `references/example-bds-poland.md` as the quality benchmark for depth and structure (it's a sales role at a B2B SaaS company; take the format, not the content, for other functions).

## Process

1. **Parse the JD** into: title, location/work mode, team, reporting line, market/segment, responsibilities, requirements, nice-to-haves, language requirements, process notes.
2. **Infer the business context**: why the role exists now (for example a market entry or a founding role), what success looks like at 3/6/12 months, and the main challenges (for example no existing brand in the market, long sales cycles, a founding hire, a scarce skill set). Mark inferences clearly as *inferred*.
3. **Classify requirements**:
   - **Knock-out (KO):** binary gates that can't be trained, such as a required language level, location or right to work, or a minimum closing experience if the JD is explicit.
   - **Must-have:** core to performance from day one.
   - **Nice-to-have:** accelerators.
   - Flag anything ambiguous, unrealistic or contradictory (for example "1–2 years' experience" alongside "C-level engagement" and "founding role").
4. **Define 5–7 competencies** (must-haves first). First check `competency-library.md`: if a JD requirement maps to a library competency (for example multitasking, prioritisation, deadlines or high-velocity work → **Planning & Organization**), use the official competency name and list the indicators that matter most for this role. Mark these competencies "(library)" — or "(company framework)" if the company supplied its own. Only define new competencies where the library has no match. For each, give a one-line definition, the JD lines it comes from, a weight (all weights sum to 100%), and the linked company value(s). Always add a **Values alignment** competency (the company's values, or the default value set if unknown — say which) with a weight of 10–15%.
5. **Build the CBI question bank**: for each competency, write 2 primary behavioural questions ("Tell me about a time…") and, for each question, CARE probes:
   - C — context probe
   - A — action probe
   - R — role/ownership probe
   - E — effect/result probe (ask for numbers)
   Then list **look-fors** (what a 3–4 answer contains) and **red flags** (what a 1–2 answer looks like). Add 1–2 motivation and business-understanding questions (for example "Why [company], why this role, why now?" and "Explain in your own words what [product] does and who buys it").
6. **Screening criteria for the CV screener**: list the keywords, titles, industries, metrics and signals a CV should show for each requirement, so cv-screener can reuse them.
7. **Open questions for the hiring manager**: 3–5 items to clarify (for example quota, ramp, target accounts and comp for sales; team size, stack and on-call for engineering; req load and tools for recruiting).

## Output format

Use these headings:

1. **Role snapshot** — 4–6 bullets
2. **Why this role exists and what success looks like** (3 / 6 / 12 months)
3. **Requirements matrix** — table: Requirement | Type (KO / Must / Nice) | Evidence to look for in CV | Evidence to look for in interview
4. **Competency model** — table: # | Competency | Definition | JD source | Weight | Company value
5. **CBI question bank (CARE)** — per competency: questions, CARE probes, look-fors, red flags
6. **Motivation and business-understanding questions**
7. **JD risks and clarifications for the hiring manager**

Keep it scannable. Present it in the reply. If the user wants to keep or share it, offer to make it a doc.

## Quality bar

- Every competency traces back to a JD line, with no invented requirements. Inferred ones are labelled as inferred.
- Questions ask about real past behaviour, not hypotheticals (one situational question per role at most, labelled as such).
- CARE probes are specific to the role's context (its customers, buyers, product, market stage and team setup from the Company Profile and JD).
- No questions touch protected characteristics.
