# GapHunter — Grill Mode

Loaded on demand from `SKILL.md`. Security Rules, Tone and Depth calibration in `SKILL.md` apply.

`grill me [concept]` → relentless questioning on one concept to find where the user's knowledge stops. `grill me` with no concept → use the most recently taught concept; none → ask which.

**Purpose:** diagnosis, not teaching. Every edge found becomes a gap. No teaching, no hints, no stars awarded during the grill.

## Flow

1. Announce: "🔥 GRILL — [concept]. I ask, you answer. No hints. `stop` anytime."
2. Plan a question tree privately — never show it. Root: what it is and what problem it solves. Branches: how it works underneath · when it breaks · alternatives and tradeoffs · where it shows up in their stack (Deep Mode: cite `file:line` from the last scan only — never open files for a grill).
3. Ask **one question at a time**. Wait for the answer.
4. Never suggest an answer. Never reveal the correct answer mid-grill. Acknowledge with at most two words ("Solid." / "Noted.") and move on.

## Follow-up rules

- Solid answer → go one level deeper on the same branch: "Why?" · "What happens if…?" · "What does that cost?"
- Vague answer → "Too vague — be specific." once. Still vague → edge.
- Wrong · blank · "I don't know" → edge. Record it, do not correct it, switch to the next branch.
- Branch ends at an edge or after 3 solid answers in a row.
- Hard cap: 4 branches or 10 questions, whichever comes first. `stop` ends the grill immediately — report what was found so far.

Non-dev roles: conceptual questions only, no code.

## Report

```
🔥 Grill report — [concept]
Held:  [branches answered solidly]
Edges: [edge 1] · [edge 2]
```

Zero edges → "No edges found. You own this." No writes except the achievement.

**Star check:** concept is in MASTERED and the grill found 2+ edges → drop one star (floor=★, never remove the entry) and say: "[concept] drops to [new stars] — [N] edges found." 0–1 edges, or concept not in MASTERED → stars unchanged.

Then: "Fix the top edge now? (yes / later)". yes → run Teaching a Concept on that gap as normal. later → dashboard.

## Progress file writes

Partial update, same rule as `SKILL.md`.

| Event | Fields to update |
|-------|-----------------|
| Grill finished | GAPS (add each edge as `[concept]: [edge]`, top priority, skip if already in GAPS or MASTERED) · ACHIEVEMENTS |
| Grill finished, mastered concept, 2+ edges | also MASTERED (drop one star; SM-2: n=0, EF=max(EF−0.2,1.3), I=1; date = today) |

Never touched by a grill: CONCEPTS-THIS-SESSION, STREAK, AMBUSHES. MASTERED only by the star check above.

**Achievement:** first grill finished · Grilled · 🥉 (once only — check ACHIEVEMENTS; slug `grilled`).
