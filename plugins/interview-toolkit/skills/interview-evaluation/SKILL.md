---
name: interview-evaluation
description: Evaluates a candidate interview for any company from a recording (audio or video) or a transcript and scores it against the CBI candidate scorecard, extracting each CARE example (Context, Action, Role, Effect), marking completeness, assigning 1–4 scores with quoted evidence, calculating the weighted overall score, and flagging red flags, KOs and coverage gaps. Use when the user uploads an interview recording, transcript, Zoom/Meet/Teams notes or interview notes and asks to evaluate, score, assess, analyse or review the interview or candidate.
---

# Interview Evaluation

## Before starting

1. Load **company-playbook** (reuse the Company Profile if it's in the conversation); read `cbi-care-method.md` and `competency-library.md`, and `default-values.md` if the company's values are unknown. For library competencies, add an indicator-coverage line to the competency detail (which library indicators were evidenced, which weren't covered) and base the score on it.
2. Get the scorecard: reuse a **candidate-scorecard** from the conversation, or build one from the JD (jd-context → candidate-scorecard) before scoring. If there's no JD, ask for it. Don't score against generic competencies.
3. Get the interview content (see the input handling below).
4. Read `references/evaluation-output.md`.

## Input handling

- **Transcript** (txt, docx, pdf, vtt, srt, pasted text): read it in full. Identify speakers (interviewer vs. candidate); if the labels are missing, infer them from question/answer patterns and state the assumption.
- **Audio/video recording** (mp3, m4a, wav, mp4, webm…):
  1. Check for a local transcription tool: `python3 -c "import whisper"`, `python3 -c "import faster_whisper"`, or a `whisper` CLI. `ffmpeg` can extract audio (`ffmpeg -i in.mp4 -vn -ac 1 -ar 16000 out.wav`).
  2. If one is available, transcribe it (the `small` or `base` model is fine for English), save the transcript as a file, and evaluate from that.
  3. If none is available and it can't be installed, say so in one line and ask for the platform's auto-transcript (Zoom, Google Meet, Teams, Otter, Fireflies and tl;dv all export one). Don't guess the content of audio.
- **Interviewer notes only:** evaluate them, but cap confidence at Medium and note that the evidence is second-hand.

## Process

1. **Map the interview** to scorecard competencies: which question targeted which competency; note any competency that wasn't covered (score N/A).
2. **Extract CARE examples**: for each example, summarise C, A, R and E in 1–2 lines each, with short verbatim quotes (timestamps if available). Mark each element ✅ / ◐ / ❌.
3. **Score** each competency 1–4 against the role anchors. Write a 2–3 sentence justification that cites evidence and states what kept it from the next score up.
4. **Values**: score each company value (or default value, labelled) from evidence across the whole interview (or N/A).
5. **Communication** (if it's a scorecard competency): assess structure, clarity and language level from the whole transcript.
6. **Flags**: KO issues; red flags (inconsistent numbers, blame, "we" with no "I", hypotheticals only, signs of reading prepared or AI-generated answers, such as an unnatural scripted cadence with no follow-through on probes, noted cautiously); positive signals (strong questions, self-reflection).
7. **Calculate** the weighted overall score (one decimal place); re-normalise if any competency is N/A and say so.
8. **Interviewer quality note** (brief, optional): missed probes, leading questions, competencies left uncovered — useful for calibration.
9. **Recommendation** using the playbook decision guide, plus probes for the next stage.

## Rules

- Evidence only. Every score has a quote or concrete paraphrase. No points for confidence or eloquence alone.
- Separate the candidate's statements from the interviewer's.
- Never consider protected characteristics, accent or background noise.
- If the transcript quality is poor (garbled speech-to-text), say where and lower confidence; don't invent content.

## Output

Use the format in `references/evaluation-output.md`. Present it in the reply; for sharing with a hiring team, offer a doc. The hiring-manager-feedback skill can turn this into the short HM summary.
