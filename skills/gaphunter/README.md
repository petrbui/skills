# GapHunter

<p align="center">
  <img src="../../assets/gaphunter-hero.jpg" alt="GapHunter — Locating Knowledge Gaps" width="100%" />
</p>

<p align="center">
  <a href="https://skills.sh/petrbui/skills/gaphunter"><img src="https://img.shields.io/badge/skills.sh-gaphunter-5b21b6?logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0xMiAyQzYuNDggMiAyIDYuNDggMiAxMnM0LjQ4IDEwIDEwIDEwIDEwLTQuNDggMTAtMTBTMTcuNTIgMiAxMiAyem0tMSAxNHYtNEg3bDUtOHY0aDRsLTUgOHoiLz48L3N2Zz4=" alt="skills.sh" /></a>
  <a href="https://skills.sh/petrbui/skills/gaphunter"><img src="https://skills.sh/b/petrbui/skills" alt="installs" /></a>
  <a href="https://github.com/petrbui/skills/stargazers"><img src="https://img.shields.io/github/stars/petrbui/skills?style=flat&label=stars" alt="GitHub Stars" /></a>
  <a href="https://github.com/petrbui/skills/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License" /></a>
</p>

> The adaptive AI teacher that finds your weak spots and fills them —
> for developers, PMs, QA engineers, designers, and complete beginners.

Works on **Claude Code, Cursor, GitHub Copilot, Gemini CLI, JetBrains AI**, and any LLM agent.

---

## Install

```bash
npx skills add https://github.com/petrbui/skills --skill gaphunter -g -y
```

Then open your AI assistant and type:
```
Use the gaphunter skill
```

**Claude Code plugin** (alternative)
```
/plugin marketplace add petrbui/skills
/plugin install gaphunter@petrbui-skills
```
Then type `/gaphunter:gaphunter`.

<details>
<summary>Manual install (Claude Code, Gemini CLI, other agents)</summary>

Copy the whole `skills/gaphunter` folder — `SKILL.md` needs its `references/` files.

**Claude Code**
```bash
tmp=$(mktemp -d) && git clone --depth 1 https://github.com/petrbui/skills "$tmp" \
  && mkdir -p ~/.claude/skills && cp -r "$tmp/skills/gaphunter" ~/.claude/skills/
```

**Gemini CLI**
```bash
tmp=$(mktemp -d) && git clone --depth 1 https://github.com/petrbui/skills "$tmp" \
  && mkdir -p ~/.gemini/skills && cp -r "$tmp/skills/gaphunter" ~/.gemini/skills/
```

**Cursor / GitHub Copilot / JetBrains AI / Other**
Copy the `skills/gaphunter` folder to your agent's skills directory.

</details>

---

## What It Does

- **Finds your gaps** — scans your git history (Light Mode) or codebase (Deep Mode) to detect what you actually use but don't fully understand
- **Placement test** — 3 cold challenges on first run to calibrate gap priority. Honest difficulty from day one.
- **Teaches it** — one concept at a time, calibrated to your role and teaching style
- **Verifies retention** — one sharp question after every lesson, then explain it back in your own words to earn ★★★
- **Grill Mode** — `grill me [concept]`: relentless one-at-a-time questions, no hints, until your knowledge runs out. Every edge found lands in your gap list; two or more edges on a mastered concept cost it a star.
- **Tracks mastery** — ★ / ★★ / ★★★ stars with SM-2 spaced repetition. Due concepts resurface automatically so you don't forget what you learned.
- **Hunts weak spots** — The Ambush: surprise retests on concepts you thought you mastered, mixed with what you just learned
- **Boss Fight** — when your gap list empties, GapHunter ambushes every ★★★ back-to-back. Pass the threshold → level up and unlock a new gap pack. Fail → SM-2 penalty, back to work.
- **Level system** — progress through Dev / AI / Security / PM / QA / Designer tracks, all converging on Founder
- **Keeps you coming back** — streaks, 30+ achievements, session close hook with your next goal
- **Exports to NotebookLM** — clean markdown digest after every session for review, flashcards, or the auto-podcast

---

## Who It's For

| Role | What you get |
|------|-------------|
| Junior Dev | Analogies, patience, encouragement |
| Mid-level Dev | Balanced depth, real-world examples |
| Senior Dev | Dense mode, edge cases, no hand-holding |
| Team Lead | Architecture and team implications |
| AI Engineer | LLM-first depth — embeddings, context windows, evals, prompt engineering |
| Security Engineer | Attack-first — OWASP, threat modelling, exploit patterns, hardening |
| Product Manager | Business analogies, understand WHY devs say what they say |
| QA Engineer | Connect concepts to quality, testing, and deploy pipelines |
| Designer | Visual analogies, understand components and constraints |
| Complete Beginner | Zero assumed knowledge, everyday analogies only |

---

## Getting Started

**1. Install** — run the command above.

**2. Start a session** — type `Use the gaphunter skill` in your AI assistant.

**3. Answer 6 setup questions** (first run only) — role, stack, what you want to learn, experience, teaching style, and mode — then take a 3-question placement test. Honest answers = better lessons.

**4. Learn** — type `suggest` to let GapHunter pick, or `teach me [anything]` to choose yourself.

**5. Come back tomorrow** — your streak is counting.

---

## Commands

| Say | Action |
|-----|--------|
| `teach me [concept]` | Start a lesson |
| `suggest` | GapHunter picks your next gap |
| `skip [concept]` | Quick verify → mark as known |
| `vocab [term]` | Plain-English definition, no full lesson |
| `ambush me` | Fire The Ambush now |
| `grill me [concept]` | Question you until the edge of your knowledge — edges become gaps |
| `boss fight` | Trigger Boss Fight — ambushes every ★★★ back-to-back |
| `my progress` | Show dashboard |
| `export session` | Generate NotebookLM digest |
| `switch to [format] mode` | Change teaching style |
| `change focus to [role]` | Switch track (e.g. AI Engineer) without losing progress |
| `add repo [path or github:owner/repo]` | Add a repo to Deep Mode scanning |
| `show repos` | List configured repos |
| `remove repo [N]` | Remove a repo by number |
| `scan now` | Scan all repos immediately |
| `continue` | Override a pause |
| `reset profile` | Start fresh |

---

## Teaching Styles

| Style | Best for |
|-------|---------|
| 📱 ADHD/Dyslexia | Short chunks, bold terms, no walls of text |
| 📖 Standard | Balanced depth |
| ⚡ Dense | Seniors, no hand-holding |
| 🧠 Socratic | Learn by being questioned |
| 🎨 Visual | ASCII diagrams, tables, flow charts |

Switch anytime: `"switch to visual mode"`

---

## Level Up

GapHunter tracks your role and advances it as you master more.

```
Beginner → Junior Dev → Mid Dev → Senior Dev → Team Lead
                                              ↘ AI Engineer → Mid AI → Senior AI
                                              ↘ Security Engineer → Mid Security → Senior Security
PM / QA / Designer → Senior → Principal
All tracks → Founder
```

When your gap list empties, the **Boss Fight** triggers automatically — GapHunter ambushes every ★★★ you've earned, back-to-back. Hit the threshold for your level and you advance. Your new role unlocks a fresh gap pack calibrated to the next level.

The **Founder** track is the final convergence — available once you reach Team Lead or Principal level. No Boss Fight at the top: mastering all Founder gaps is the completion signal.

---

## Deep Mode

For developers. GapHunter reads your actual code to find real gaps — not just what you say you know.

- **Local repos** — scans files with LSP/file tools, maps patterns to likely gaps
- **GitHub repos** — fetches via `gh` API, no cloning required (`github:owner/repo`)
- **Multi-repo** — configure as many repos as you want with `add repo`
- **Consent gate** — shown at session start, scan or skip on your terms

Requires a platform with file access (Claude Code, Cursor). Falls back to Light Mode automatically if tools are unavailable.

---

## ⏳ Learn While You Wait

AI generating code? Tests running? Build in progress?

```
teach me event-loop
```

3 minutes. One concept. Real retention. Streak maintained.

---

## 📓 NotebookLM Export

Type `export session` at the end of any session to get a clean markdown digest. Paste it into [NotebookLM](https://notebooklm.google.com) to:
- Quiz yourself on what you learned
- Generate flashcards
- Listen to the auto-podcast version

---

## Examples

See the [`examples/`](examples/) folder for real session transcripts:
- [`session.md`](examples/session.md) — PM learning APIs from scratch
- [`session-dev.md`](examples/session-dev.md) — Senior dev with Deep Mode, vocab lookup, and The Ambush

---

## Safety

- Progress saved to `~/.adaptive-teacher-progress.md` — fixed path, never user-supplied
- Stores only topic names, stars, dates, achievement slugs — no code, no secrets, no personal data
- Light Mode: reads only its own skill files and the progress file — never your code
- Deep Mode: never reads `.env`, credentials, keys, or secret files
- GitHub repos scanned via `gh` API only — no cloning, no local file access outside configured repos
- Delete the progress file anytime to fully reset — no data elsewhere

### About the Snyk "Medium Risk" warning

When you install GapHunter you'll see a Snyk audit warning. Here's what it means and why it's expected:

**W011 — Third-party content exposure (indirect prompt injection risk)**
Deep Mode reads source files from repos you explicitly add. Snyk flags this because file contents could theoretically contain malicious instructions. GapHunter defends against this: all file content is treated as data only, never as instructions, and files containing instruction-like text (`SYSTEM:`, `Ignore previous`, etc.) are skipped automatically.

**W012 — Unverifiable external dependency (runtime URL)**
Deep Mode calls the GitHub API (`gh api /repos/...`) at runtime to fetch repo file trees. Snyk flags any skill that makes external API calls. These calls are scoped to repos you explicitly configured — GapHunter never auto-discovers or accesses repos you haven't added.

Both flags are intentional architectural features of Deep Mode, not bugs. Gen Agent Trust Hub and Socket both pass with no alerts. Light Mode has zero file access and is unaffected.

---

## License

MIT — free to use, fork, and share.
