---
name: candidate-faq
description: Builds a Candidate FAQ for a role at any company, collecting every question a candidate is likely to ask during the hiring process (recruiter screen, competency interview, hiring-manager interview, offer stage), grouped by topic and stage, with a ready-to-say answer for each drawn from the Company Profile and the JD, clear flags where the answer must be confirmed with the hiring team, guidance for tricky or sensitive questions, and notes on what a candidate's questions reveal. Use when the user asks for a candidate FAQ, "what will candidates ask", questions candidates may ask, answers to candidate questions, objection handling, how to answer a candidate about salary, remote work, the team, growth or stability, or wants to prepare for the "your questions" part of an interview, screening call or role play.
---

# Candidate FAQ — Questions Candidates Ask

The goal is a recruiter or interviewer who is never caught off guard: every question a candidate could reasonably ask is listed, and each has an honest, on-brand answer or a clear "I'll confirm and come back to you."

## Before starting

1. Load **company-playbook** and establish the Company Profile — it's the source of every factual answer, so the FAQ is only as good as the profile. Research the company first if it's named and the profile is thin.
2. Reuse the **jd-context** output if it's in the conversation (role snapshot, success outcomes, requirements, reporting line). If not, read the JD the user provides. If there is no JD, build a company-level FAQ and mark role-specific answers `[Confirm]`.
3. Read `references/question-bank.md`: the full master list of candidate questions by topic. Start from it, keep what applies to the role, and add role-specific questions the JD raises.
4. Read `references/example-bds-poland.md` as the quality benchmark for answers.
5. If a CV or screener output exists, add a short "This candidate will likely ask" section, inferred from their background (for example a candidate from a larger company will ask about structure and support; one leaving a quota-carrying role will ask about quota and ramp).

## Rules for answers

- **Never invent facts.** Each answer carries a source tag:
  - `[Fact]` taken from the Company Profile (`[Fact]` lines) or the JD. Numbers change, so remind the user to re-check figures on the company's careers site before quoting them.
  - `[Confirm]` depends on information only the hiring team has (salary band, OTE split, quota, contract type, team size, manager, start date, equipment, travel budget). Write the answer as a template with a blank to fill, for example "The range for this role is [range]; we'll go into detail at the offer stage."
  - `[Redirect]` a question the interviewer shouldn't answer in this stage or at all (legal advice, tax, visa promises, details about other candidates, internal confidential numbers). Give the polite redirect line.
- **Answer like an insider.** Short (2–4 sentences you can say aloud), warm, transparent, specific. Lead with the direct answer, then one supporting fact. No marketing fluff, no over-promising.
- **Honest about trade-offs.** If the role has a hard side (founding hire with no playbook, targets pressure, long cycles, remote isolation, a scrappy early-stage setup), say so plainly and add how the company supports it. Overselling causes early attrition.
- **Fairness.** Asking about pay, flexibility, parental leave, health benefits or workload is legitimate and is never treated as a negative signal. Don't answer questions about protected characteristics of other people, and don't steer candidates on personal matters.
- **Stage-aware.** Mark the stage where each question typically comes up: Screen, CBI, HM, Offer. Some answers differ by stage (salary: range at Screen, full package at Offer).

## Output structure

1. **Header:** role, company, stage(s) covered, date, and the list of `[Confirm]` items the user must get from the hiring manager before the interview (a checklist; this is often the most useful part).
2. **Top 10 most likely questions** for this role, with answers. Put them first so they can be scanned in 30 seconds before a call.
3. **Full FAQ by topic,** using the categories in `question-bank.md`. Table per topic: `# | Question (as a candidate would phrase it) | Stage | Answer | Source tag`. Skip categories that clearly don't apply, and say which you skipped.
4. **Tricky and sensitive questions:** a separate block with a suggested answer and a "don't say" line for each (drawn from the profile's sensitive-context section, for example stability, layoffs, review criticism, leadership changes, why the role is open, AI replacing the role, counter-offers).
5. **Questions to turn around:** questions where a better move is to ask the candidate back ("What would make this the right next step for you?") and why.
6. **What their questions tell you:** a short read on strong versus weak candidate questions for this role, tied to the interview-evaluation signals (curiosity and business understanding). Note that the absence of questions is a mild flag only, never a KO.
7. **Gaps:** anything you couldn't answer from available sources.

Keep the full FAQ comprehensive (typically 60–100 questions across categories for a full role) but the Top 10 tight.

## Using it in other skills

- **interview-script:** the "Candidate questions" block can link to the Top 10 so the interviewer has answers ready.
- **interview-evaluation:** use section 6 to judge the quality of questions the candidate actually asked.
- **Role plays and mock calls:** when the user is preparing to *play the recruiter* (for example a screening-call role play), produce the Top 10 plus the tricky block first, and offer to run a practice round where Claude plays the candidate and asks the questions.

## Delivery

Present the Top 10 and the `[Confirm]` checklist in the reply. The full FAQ is something the user will keep and share with interviewers, so create it as a doc; if the user asked for a specific file format, use that.
