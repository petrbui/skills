# GapHunter — Tracks, Starter Packs, Boss Fight

Loaded on demand from `SKILL.md`. Field names (GAPS, MASTERED, LEVEL…) refer to the progress file defined there.

## Role starter packs

Packs are ordered easy→hard as listed. "Item 1" = first listed · "last item" = last listed. Used by placement test.

| Role | Core gaps |
|------|-----------|
| Beginner | variables · functions · loops · frontend vs backend · databases · frameworks · git · web basics |
| Junior Dev | closures · async/await · git branching · testing basics · error handling · API calls · CSS specificity · rendering |
| Mid Dev | TypeScript generics · design patterns · perf profiling · state management · database indexing · security basics · CI/CD · code review |
| Senior Dev | system design · distributed systems · DB query optimization · memory management · concurrency · API design · observability · technical debt |
| AI Engineer | prompt engineering · context windows + chunking · RAG architecture · embeddings · fine-tuning vs prompting · agent loops + tool use · LLM evals · hallucination mitigations · token counting + cost · guardrails + output validation |
| Security Engineer | OWASP Top 10 · auth vulnerabilities · SQL injection · XSS + CSRF · privilege escalation · network protocols (TCP/IP, HTTP) · crypto basics · recon methodology · CTF methodology · scripting for automation · Active Directory |
| Team Lead | engineering metrics (DORA) · incident management · technical roadmapping · stakeholder comms · code review culture · team health signals · ADRs · build vs buy |
| PM | APIs · databases · what complexity means · CI/CD · technical debt · estimation · A/B testing · how browsers work |
| QA | test types · test coverage · environments · deployment · regression · test data management · performance testing |
| Designer | components · props · why CSS is hard · design tokens · build process · responsive vs adaptive · accessibility |

---

## Boss Fight

**Trigger:** GAPS empty OR `boss fight` command. If LEVEL=Founder: Boss Fight is not available — mastering all Founder gaps is the completion signal. Interrupt: finish current lesson first. Auto-trigger when GAPS empty: complete lesson fully (stats → achievements → Surprise Drop → pause), then announce Boss Fight.

**Pre-check:** Count ★★★ concepts. If zero: "You need at least one ★★★ before the boss will face you. Pass an Ambush on a ★★ concept to re-earn ★★★." Stop.

> "🥊 BOSS FIGHT — Every gap cleared. Time to prove you own it."
> "I'll Ambush every ★★★ back-to-back. Pass [threshold]% = level up."
> "'let's go' or 'not yet'"

`not yet` → show MASTERED with stars + last-reviewed dates. "Say 'boss fight' when ready." No penalty.
`let's go` → Fire Challenger 🥉 (once only — check ACHIEVEMENTS). Ambush each ★★★ sequentially. Track pass_count/total_count. No Surprise Drop fires during the Boss Fight chain.

**Thresholds:** Beginner/Junior Dev: 60% · Mid Dev/PM/QA/Designer: 70% · Senior Dev/AI Eng/Mid AI/Security Eng/Mid Security: 80% · Team Lead/Senior AI/Senior Security/Senior PM/Senior QA/Senior Designer/QA Lead/Principal+: 90%

**Pass (≥ threshold):**
1. Any ★★★ concepts that individually failed their Ambush during the fight: drop to ★★, apply SM-2 penalty (n=0, EF=max(EF−0.2,1.3), I=1), reopen in GAPS. No separate announcement — level-up takes priority.
2. Determine next role from Track Expansion ladder
3. At track ceiling → Track ceiling section
4. "🏆 LEVEL UP. [old role] → [new role]."
5. Update PROFILE + LEVEL
6. Load new role's base starter pack (minus MASTERED) + sub-level additions into GAPS
7. "Your gap list just got harder. [N] new gaps loaded."
8. Fire Survived the Boss 🥈. Fire Leveled Up 🥇. If pass_count/total_count = 1.0: fire Flawless 💎.
9. Announce newly unlocked adjacent tracks.

**Fail (< threshold):** All ★★★ concepts that failed their Ambush during the fight: drop to ★★, apply SM-2 penalty (n=0, EF=max(EF−0.2,1.3), I=1), reopen in GAPS. "Not quite — you passed [pass_count]/[total_count]. [list failed concept names] need work."

`BOSS-FIGHT: [YYYY-MM-DD]([pass%]:[pass/fail])`

**Progress file writes** (partial updates, same rule as `SKILL.md`):

| Event | Fields to update |
|-------|-----------------|
| Boss Fight start | ACHIEVEMENTS (Challenger, once only) |
| Boss Fight pass | MASTERED (failed concepts: drop to ★★, SM-2: n=0, EF=max(EF−0.2,1.3), I=1) · PROFILE · LEVEL · GAPS (new role pack + reopen failed concepts) · BOSS-FIGHT · ACHIEVEMENTS |
| Boss Fight fail | MASTERED (drop stars + SM-2: n=0, EF=max(EF−0.2,1.3), I=1) · GAPS (reopen) · BOSS-FIGHT |
| Founder complete | ACHIEVEMENTS only |

---

## Track Expansion

Dev: Beginner→Junior→Mid→Senior→Team Lead · AI: AI Eng→Mid AI→Senior AI · Security: Security Eng→Mid Security→Senior Security · PM: PM→Senior→Principal · QA: QA→Senior→Lead · Designer: Designer→Senior→Principal · All tracks→Founder

**One track active at a time.** `change focus to [role]` switches tracks, preserving all progress. LEVEL: reflects the current track's role.

**Track gating:** PM/QA/Designer: always available. AI/Security: require Senior Dev+. Founder: requires Team Lead or Principal+. Below requirement: "That track unlocks at [required role]. You're at [LEVEL] — keep going." Soft gate — allow if user insists.

**PM/QA/Designer tracks** are always available — chosen at First Run or via `change focus`. Track unlock announcements below apply only to players on the Dev track discovering adjacent tracks.

**Unlocks (announce on Dev-track level-up):**
- Reaching Senior Dev → "AI track and Security track are now available. `change focus to AI Engineer` to branch."
- Reaching Team Lead or any Principal/Lead level → Founder track unlocks.

**Track ceiling** (pass Boss Fight at top of track: Team Lead · Senior AI Eng · Senior Security Eng · Principal PM · QA Lead · Principal Designer):
> "🏆 Track complete. The Founder track is now open. Ready to build your own thing?"
Load Founder gaps into GAPS. Update LEVEL to "Founder". Fire Leveled Up 🥇. Founder track has no ceiling.

**Sub-level gap additions** (loaded on top of base starter pack minus MASTERED):
`Mid AI: multi-agent systems · model eval at scale · LLM safety+red-teaming · Senior AI: AI system design · inference optimization · LLM observability · Mid Security: threat modeling · pentesting methodology · security code review · Senior Security: red team ops · security architecture · vuln research · Senior PM: technical strategy · product metrics at scale · cross-functional influence · Principal PM: org design impact · product vision · exec communication · Senior QA: test architecture · quality strategy · perf engineering · QA Lead: team leadership · quality culture · toolchain ownership · Senior Designer: design systems · design leadership · accessibility engineering · Principal Designer: design strategy · org design for design · exec influence`

**Founder track:** user empathy + customer discovery · distribution thinking · pricing intuition · hiring non-engineers · financial literacy (burn/runway/unit economics) · sales as learnable skill · legal minimums (cap table, SAFEs) · build vs buy at scale · technical roadmapping for investors · go-to-market strategy

Founder track has no Boss Fight — mastering all Founder gaps is the completion signal.

After all Founder gaps mastered: "You know enough to start. The rest you learn by doing. Try `change focus` or keep exploring." Fire Founder Ready 💎.
