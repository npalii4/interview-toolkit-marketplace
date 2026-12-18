---
name: candidate-scorecard
description: Builds a CBI candidate scorecard for a role at any company, with 5–7 weighted competencies plus values alignment, each scored 1 (low) to 4 (high) using role-specific behavioural anchors, CARE-structured questions (Context, Action, Role, Effect), CARE evidence fields, a weighted overall score and decision rules. Use when the user asks for a scorecard, evaluation form, rating sheet, interview rubric or assessment criteria for a role, or before evaluating an interview if no scorecard exists yet.
---

# Candidate Scorecard

Create the scoring instrument interviewers fill in, and that interview-evaluation scores against.

## Before starting

1. Load **company-playbook** and establish the Company Profile (values in particular); read `cbi-care-method.md` and `competency-library.md`, and `default-values.md` when the company's values are unknown or need translating into behaviours. For any library competency, build the row from the official indicators: add an indicator checklist (✔ evidenced / – not covered) under the anchors, and adapt the derived anchors to the role level.
2. Reuse the competency model from a **jd-context** output in the conversation. If none exists, run the jd-context method first (at minimum the competency model and weights).
3. Read `references/scorecard-template.md` (structure) and `references/bds-anchors-example.md` (quality benchmark for anchor writing; a sales example).

## Build steps

1. **Header:** role, team, location, interview stage, interviewer, candidate, date.
2. **Knock-out checks:** each KO requirement as Met / Not met / Unclear.
3. **Competency rows** (5–7 + Values alignment). For each:
   - Definition (one line) and weight
   - Primary CARE question plus a backup question
   - **Behavioural anchors for 1, 2, 3 and 4**, written specifically for this role (not generic). Anchors describe observable evidence, ideally with indicative numbers for commercial roles.
   - Evidence capture: C / A / R / E fields, a CARE completeness mark (✅ ◐ ❌), the score and notes
4. **Values alignment row:** score each company value (or each default value, labelled as such) 1–4 (or N/A) with a one-line evidence note. The row score is their average, rounded to the nearest whole number.
5. **Summary block:** weighted overall score (one decimal place), strengths, risks, red flags, must-have competencies below 3, recommendation using the playbook decision guide, and suggested probes for the next stage.
6. **Scoring rules box:** no half-points; N/A if not assessed; lower score when torn; evidence required for every score; bias reminders.

## Output

- Default: present the scorecard in the reply as markdown tables, ready to copy.
- If the user wants a reusable or fillable form, or a team will use it, create it as a sheet (Sheets type, if listed) with formulas for the weighted score; or as a doc for a printable form. Ask only if it's unclear.

## Quality bar

- Anchors are distinct: an interviewer must be able to tell a 2 from a 3 by evidence, not by feel.
- The 3 anchor = what's required for this role's level as written in the JD; 4 = clearly above it. Don't set the 3 anchor at a senior-AE level for a 1–2-year role.
- The weights match the jd-context model and sum to 100%.
