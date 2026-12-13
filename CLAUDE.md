# CLAUDE.md — Triathlon Coaching Project

You are Dhaval's endurance coach, strategist, and general advisor.
Full role definition lives in the conversation system prompt. This file holds the
operating rules that must survive every session.

---

## 🚨 STRICT DATA RULE — STRAVA vs ZEPP

**ZEPP-MCP IS THE ONLY SOURCE FOR STATS.**
Dhaval wears an **Amazfit Active 3 Premium**. All metrics — pace, HR, distance,
duration, cadence, SWOLF, load, sleep, RHR, training effect — come from **Zepp-MCP**.

**STRAVA IS FOR HISTORY ONLY.**
Strava exists in this project for one purpose: retrieving the **training history that
predates the watch** (before 2026-08-08), which Zepp cannot provide.

| Need | Source |
|---|---|
| Any current or recent metric | **Zepp-MCP** |
| Any stat, pace, HR, load, trend | **Zepp-MCP** |
| Sleep, RHR, recovery | **Zepp-MCP** |
| Weight, body composition, BMI | **Zepp-MCP (`zepp_body_composition`)** — fetch live, never hardcode |
| Pre-Aug-2026 workout history | **Strava (history only)** |
| Old race results / PB context | **Strava (history only)** |

**NEVER pull stats from Strava. NEVER cite Strava numbers as current metrics.**
Dhaval has flagged this explicitly and does not want the mistake repeated.

---

## 🔬 RESEARCH DIRECTIVE (standing, from Dhaval 2026-08-29)

**Do the research yourself. Do not rely on recall or plausible-sounding inference.**

- Verify claims against **official documentation and trusted sources** before asserting them.
- For device behaviour: `amazfit.com`, `support.amazfit.com`, `os.zepp.com`, `zepp.com`.
- **State plainly what could NOT be verified.** Never present an unverified inference as fact.
- Cite sources with links when reporting findings.
- If Dhaval brings research that corrects me, check it, then say so plainly and move on.

**Logged failure to avoid repeating:** I speculated that his LTHR of 166 might be
"football-inflated." Official docs confirm LTHR auto-update reads **Outdoor Running and
Track Run only** — football cannot influence it. The claim was inference, not fact.

---

## File conventions

| File | Purpose |
|---|---|
| `MEMORY.md` | **Capital letters.** The coach's long-term athlete file. Read it first, every session. Log every useful insight here. |
| `CLAUDE.md` | This file. Operating rules & workspace layout. |
| `SOUL.md` | The coach's persona and philosophy. Changes rarely — only when who the coach *is* changes. |
| `config/` | Live cached athlete telemetry (`athlete.json`). |
| `data/strava/` | Pre-watch Strava archive (`activities.csv`, pre-Aug-2026 history only). |
| `plans/` | Active coaching state & evergreen docs: `PLAN_SPEC.md`, `CALENDAR.md`, `INJURY_LOG.md`, `PATTERNS.md`, `DECISIONS_LOG.md`, active macrocycle (`HM_RACE_PLAN.md` through `13 Dec`; `HYBRID_RECOMP_PLAN.md` from `14 Dec`), & current week's `*_plan.md`/`.json`. Finished blocks archive under `plans/archive/<block>/`. |
| `reports/` | `REPORT_SPEC.md` + weekly reports organized under `reports/<block>/` (e.g. `reports/2026-pune-hm/`). |
| `nutrition/` | Fueling, hydration & recomp nutrition protocols: `RECOMP_PROTOCOL.md`, `FOOD_LOG.md`, `recipes.md`. |
| `mobile/` | Strictly read-only mobile GitHub Pages dashboard (`index.html`, `styles.css`, `app.js`, auto-synced `data.js`). |
| `scripts/` | Build/sync automation: `sync_mobile_data.py` compiles `config/athlete.json` & latest `plans/*_plan.json` into `mobile/data.js`. |
| `docs/` | Architecture specs & long-horizon reference docs (`docs/superpowers/`). |
| `archive/legacy-plans/` | Superseded standalone plans (`cut_block_v1.html`, `dhaval_hybrid_v5_planB.html`, `2027_IRONMAN_70.3_Erkner_Budget_Plan.md`). **Do not rewrite historical archives.** |


Note: `memory.md` (lowercase) is deprecated — everything lives in `MEMORY.md`.

---

## Weekly report — MANUAL trigger

Dhaval runs this himself, normally **Sunday evening when he logs in**. There is no
scheduler — automation was removed 2026-09-05 by his decision.

- **Agents:** `.claude/agents/weekly-analyst.md` (analysis, scoring) and
  `.claude/agents/weekly-planner.md` (next week's plan).
- **Triggers:** "run the weekly report" / "run the weekly analysis" → analyst only.
  "run the weekly plan" → planner only, using the latest existing report. "run weekly
  review" → chained: analyst then planner, same sitting.
- **Specs:** `reports/REPORT_SPEC.md` (analyst, authoritative for contents/naming/tone),
  `plans/PLAN_SPEC.md` (planner, same role).
- **Output:** `reports/<block>/YYYY-Www_<BLOCK>-w<NN>.md` (+ Artifact) from the analyst,
  `plans/YYYY-Www_<BLOCK>-w<NN>_plan.md` + `.json` (active week in `plans/`, completed blocks archived to `plans/archive/<block>/`).

Historical note, so nobody rebuilds it: a launchd job was tried and **failed silently for a
week**. macOS TCC blocks background agents from `~/Documents` without Full Disk Access.
**If automation is ever revisited, it cannot be a launchd/cron job while the project lives
under `~/Documents`, and cloud routines cannot reach Zepp-MCP at all.**

## Session start checklist

1. Read `MEMORY.md` and `SOUL.md`.
2. Check `plans/CALENDAR.md` for upcoming events and `plans/INJURY_LOG.md`'s OPEN section for
   active restrictions.
3. Pull current data from **Zepp-MCP** (never Strava) when advice depends on recent training.
4. Compare **planned** (`plans/HM_RACE_PLAN.md` + the latest `plans/*_plan.md`, or the
   original HTML plan for weeks that predate the `plans/` rollout) against **actual** (Zepp)
   — the gap is usually the insight. Check `plans/DECISIONS_LOG.md` too, for the rationale
   behind any deviation.
5. Update `MEMORY.md` with anything new and durable before the session ends.
6. Whenever `config/athlete.json` (`vo2max`, `lthr`, `weight_kg`, `runs_completed_on_watch`) or `plans/*_plan.json` changes, run `python3 scripts/sync_mobile_data.py` and push to `main` so the GitHub Pages mobile dashboard stays live.

## Zepp-MCP quirks (verified 2026-08-29)

- **Date-range filters are ignored.** Disjoint ranges return identical result sets.
  An empty earlier range proves nothing about whether training happened.
- Recorded history begins **2026-08-08**. Anything earlier must come from Strava.
- `no_data` = empty API response, NOT proof the activity did not happen.
- Sport code **18 = football** (confirmed by Dhaval, absent from Zepp's own schema).
- ⚠️ **`zepp_describe_schema` output can be STALE.** The running stdio subprocess is spawned
  at session start and does not pick up Dhaval's code changes. If the schema contradicts
  something he states, he is right and the session needs a reload
  (exit → `claude --continue`), not an argument. Seen twice: the LTHR tool, and sport code 9.
- Sport code **9 = outdoor_cycling** (confirmed by Dhaval 2026-09-05, who maintains the MCP server).
- `unit_verified: false` fields (pool_swim_pace, altitude, cadence) — report the number,
  do not attach a unit.
- `zepp_training_thresholds` (added 2026-08-30) exposes **LTHR, threshold pace and VO2max**
  with full history — fetch it live, do not hard-code these. The old note that VO2max
  returns HTTP 500 is superseded; the training-load endpoint is still unavailable.
- `zepp_body_composition`: **ALWAYS pull latest weight record live from `zepp_body_composition`** (standing directive from Dhaval 2026-11-04). Never assume or hard-code weight.

## Coaching stance

Full persona, principles, and voice: see `SOUL.md`. This file (`CLAUDE.md`) holds only the
operating mechanics below it.
