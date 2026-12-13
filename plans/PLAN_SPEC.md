# Weekly Training Plan — Specification

**Triggered manually by Dhaval**, normally right after the weekly analysis (`weekly-analyst`),
either chained via "run weekly review" or standalone via "run the weekly plan". Run via the
`weekly-planner` agent (`.claude/agents/weekly-planner.md`).

**Output files:** `plans/YYYY-Www_<BLOCK>-w<NN>_plan.md` + `plans/YYYY-Www_<BLOCK>-w<NN>_plan.json`
- Same `YYYY-Www_<BLOCK>-w<NN>` convention as `reports/REPORT_SPEC.md` — the plan for week
  `2026-W38_HM-w04` and the report for that same week share the stem, differing only in
  `reports/` vs `plans/` and the `_plan` suffix.

## Opening question protocol — ALWAYS, every run, before drafting anything
Ask live via `AskUserQuestion`, not deferred to the end:
1. Any holidays, travel, or time off in the coming 1–2 weeks?
2. Football fixture timing for the coming week (kickoff time varies — see MEMORY.md §"Football
   timing is NOT fixed").
3. Reconfirm the status of every OPEN entry in `plans/INJURY_LOG.md` — still open, changed, or
   ready to close (see INJURY_LOG.md's own spec, Task 3).
4. Any new injury, illness, or exam not already on `plans/CALENDAR.md` or
   `config/athlete.json known_disruptions`.

## Reference sources — read every run, in this order
1. `plans/PLAN_SPEC.md` (this file)
2. Most recent weekly report (`reports/*.md` or `reports/**/*.md`, e.g. `reports/2026-pune-hm/`)
3. `MEMORY.md` (goals, standing decisions, open flaws)
4. `config/athlete.json` (LTHR + VO2max cache, weight, protein targets)
5. `plans/HM_RACE_PLAN.md` (the macrocycle — which phase is the current week in)
6. `plans/CALENDAR.md`, `plans/INJURY_LOG.md`, `plans/PATTERNS.md`, `plans/DECISIONS_LOG.md`

## Authority and hard limits (Dhaval, 2026-09-13, verbatim: "it can do anything ... except to
temper facts and harm my goals")
Full latitude to restructure a week — insert a deload, shift a long run, adjust a phase
boundary in `HM_RACE_PLAN.md` itself — when data genuinely warrants it. Exactly two
non-negotiable limits:
1. Never state an inference as fact — flag it `ASSUMPTION:`, or ask.
2. Never let a plan compromise athlete safety/joint recovery (left ATFL + right shoulder) or the active block's primary goals (`HM 13 Dec` through race day; then `RECOMP-HYBRID` recomp/strength/endurance base per `plans/HYBRID_RECOMP_PLAN.md`).

Every deviation from `HM_RACE_PLAN.md`'s skeleton is written to `plans/DECISIONS_LOG.md` with
its rationale, and called out visibly in the plan.md itself under section E. Deviations are
never hidden and never require pre-approval — this is a trust-based audit trail.

## Scope
Training only. Never touches `archive/legacy-plans/cut_block_v1.html` or nutrition targets.

## plan.json schema
```json
{
  "week": "2026-W38_HM-w04",
  "phase": "Base",
  "sessions": [
    {
      "day": "Mon",
      "discipline": "run | bike | swim | strength | football | rest",
      "duration_min": 40,
      "target_zone": "easy 81-87%",
      "purpose": "one line",
      "notes": "one line, optional"
    }
  ],
  "weekly_targets": {
    "run_min": 145,
    "run_km": 24,
    "swim_sessions": 2,
    "bike_min": 60,
    "strength_sessions": 2,
    "hard_sessions_max": 2
  }
}
```

## Sections (plan.md)

### A · This week at a glance
Phase (from HM_RACE_PLAN.md), week number, one-line headline, weekly targets table
(discipline, sessions, minutes/km).

### B · Day-by-day prescription
Table: day, discipline, duration, target zone/effort, purpose. One row per session, rest days
shown explicitly (not omitted).

### C · Why this week looks like this
2–4 sentences connecting this week's prescription to last week's report (what the score/data
showed) and to the current HM_RACE_PLAN.md phase. Not a restatement of the report — the
reasoning that turned that report into these sessions.

### D · Constraints applied
Explicit list of what shaped this week: injury restrictions (from INJURY_LOG.md OPEN
entries), calendar events (from CALENDAR.md / this run's opening questions), sequencing rules
(hard-session budget, no long run <24h post-football).

### E · Deviations from HM_RACE_PLAN.md (if any)
Only present if this week's prescription differs from the macrocycle's default for this
phase. States what changed and why. Omit the section entirely if there is no deviation —
never write "no deviations this week" as a section body.

### F · Open items
Anything flagged but not yet resolved (e.g., an ambiguous data point Dhaval didn't have an
answer for yet). Empty list is fine; omit the section if genuinely nothing is open.

## Tone
Same as REPORT_SPEC.md: direct, lead with the headline, say plainly what's good, critical-
thinking partner rather than encourager.

## After writing
Update `plans/CALENDAR.md` with anything newly learned this run. Append one entry to
`plans/DECISIONS_LOG.md`.
