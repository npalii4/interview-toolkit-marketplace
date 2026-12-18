# Interview toolkit: plugin marketplace

A Claude Code plugin marketplace with **Interview toolkit**. It's a company-agnostic plugin for competency-based candidate assessment: company profile, JD analysis with CBI/CARE questions, CV-to-JD match scoring, a 1–4 scorecard, a timed interview script, interview evaluation, hiring-manager feedback and a Candidate FAQ.

## Install (Claude Code)

```
/plugin marketplace add npalii4/interview-toolkit-marketplace
/plugin install interview-toolkit@interview-toolkit-marketplace
```

## Update

Bump `version` in `plugins/interview-toolkit/.claude-plugin/plugin.json` (and in `.claude-plugin/marketplace.json`), push, then in Claude Code:

```
/plugin marketplace update interview-toolkit-marketplace
```

## Contents

See [plugins/interview-toolkit/README.md](plugins/interview-toolkit/README.md). The worked examples are fictional.
