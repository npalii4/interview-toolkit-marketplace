# Worked Example — Screening Candidate X against the Business Development Specialist (Poland) JD

> **About this example:** a fictional benchmark built around an invented B2B SaaS company, "Company X", that sells deal-room software to finance and M&A teams. The people, companies and figures are made up; any resemblance to a real company or person is coincidental. Copy its structure, depth and evidence standard — never its company facts. For another company, every fact comes from that company's own profile.

Input CV: `example-cv-anonymised.md`. JD analysis: `jd-context/references/example-bds-poland.md`.
This example shows the most important rule of the algorithm: **a solid profile with a decent match % is still rejected when a knock-out requirement isn't met.**

## Header

**Candidate X** · Match **64%** · Band without KO: *Consider* · **Recommendation: Reject (KO)** · Confidence: **Medium** (clear roles and several numbers, but no quota/attainment figures and some overlapping dates)

## Knock-out checks

| KO requirement | Status | Evidence |
|---|---|---|
| Native Polish | ❌ Not met | Languages listed: Lithuanian (native), English (advanced). No Polish. |
| Based in Warsaw or nearby | ❌ Not met | Located in Lithuania. Relocation not mentioned. |
| English C1+ | ◐ Unclear | "Advanced" (likely C1); sells to EU, UK and US clients. Would need confirmation on a call. |

## Breakdown

| Requirement | Type | Weight | Score 0–4 | CV evidence | Gap / risk |
|---|---|---|---|---|---|
| 1–2 yrs full 360 closing, B2B | Must | 20% | 3 | 7 yrs; full-cycle BDM roles at Companies A, C and F (prospect → discovery → negotiate → close) | No quota or attainment stated; well above the 1–2-yr level (seniority and comp fit risk) |
| Pipeline management and closing track record | Must | 20% | 2 | 6 clients in 9 months; 5 deals in 9 months with a 2-month cycle; deals of €70K+ and €8K+ | Deal counts and values modest and not tied to targets; no pipeline or coverage metrics |
| High-velocity sales and C-level engagement | Must | 15% | 3 | Heavy outbound (most first meetings booked on the team in Q2 2026); group-level vendor negotiations | Buyer seniority (C-level) not explicitly stated |
| Pitching and discovery | Must | 15% | 3 | Leads discovery calls and commercial negotiations; prepares and presents offers | Verify English fluency and pitch structure live |
| SaaS / financial industry | Nice | 7.5% | 2 | Economics degree; closed an insurer retainer; logistics SaaS and adtech | No SaaS-for-finance or M&A exposure |
| Events / network building | Nice | 7.5% | 2 | Launched a webinar channel at Company F | No in-person event or community work |
| Quantified results | Impact | 5% | 3 | Top account manager for 6 months in a row; €40–50K monthly margin; +35% QoQ; 0 → €30K monthly revenue in 5 months | Strongest numbers come from account management, not new-logo closing |
| Progression and tenure | Impact | 5% | 2 | Moved up to Sr. BDM / BD Lead | Three roles of 6–9 months in 2024–2026; overlapping dates (Company F overlaps E and D) |
| Environment relevance | Impact | 5% | 2 | B2B SaaS, agency, e-commerce, international clients | No M&A, banking/advisory or enterprise-finance buyers |
| **Total** | | 100% | | | **64%** |

Calculation: `scripts/match_score.py`; the KO override changes the band from Consider to Reject (KO).

## Top strengths

1. A builder profile: launched outbound from scratch twice and opened new channels. Strong founding-role signal.
2. Proven outbound hunter: led the team in first meetings booked; most closed deals came from personal outbound.
3. Proven high performance in a quantified environment: top account manager for 6 months in a row.

## Top gaps / risks

1. **KO:** no Polish; not based in Warsaw.
2. Closing results aren't tied to quota; deal volumes and values are modest for the seniority.
3. Short recent tenures and overlapping dates need explaining.

## Screening-call CARE questions (if the HM waives the KOs or the candidate is redirected to another role)

1. **Closing vs. target:** "Tell me about your most recent quarter at Company A. What was your target and where did you land?" C: target, segment · A: how you built the pipeline · R: your deals vs. lead-gen-sourced deals · E: attainment %, average deal size.
2. **Senior engagement:** "Tell me about a negotiation where the decision-maker was a C-level or partner-level person." C/A/R/E with a focus on R: who led the meeting?
3. **Tenure:** "Walk me through your moves in 2025–2026. What drove each one?" (Context and the candidate's role in each decision.)
4. **Dates:** "Your CV shows Company F running alongside your own company and Company D. How did that work in practice?"

## Recommendation

Reject (KO) for the Poland BDS role: native Polish and Warsaw location are hard requirements. The profile (outbound builder, international B2B, English-speaking) is worth flagging to the TA team for other Company X Key Accounts or Commercial roles that don't require Polish, and adding to the talent community.

*The % is a screening aid, not a hiring decision.*
