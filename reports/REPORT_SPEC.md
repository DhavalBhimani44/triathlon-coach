# Weekly Training Report — Specification

**Triggered manually by Dhaval**, normally Sunday evening. Run via the
`weekly-analyst` agent (`.claude/agents/weekly-analyst.md`).
Covers the training week **Monday → Sunday** (Asia/Kolkata).

**Output file:** `reports/<block>/YYYY-Www_<BLOCK>-w<NN>.md` (e.g. `reports/2026-pune-hm/2026-W36_HM-w02.md`)
- `YYYY-Www` = ISO year + ISO week (sorts chronologically forever)
- `<BLOCK>` = `HM` (to 13 Dec 2026) → `RECOMP` (14 Dec 2026–Mar 2027 Rajkot Recomp/Hybrid Base) → `2027` blocks post-Germany move
- `<NN>` = week number within that block, zero-padded
- Race weeks get a `-RACE` suffix. Examples: `2026-W36_HM-w02.md`, `2026-W50_HM-w16-RACE.md`

**Also published as an Artifact** (same content, charts for zones / load / sleep trends).

## Data rules
- **ALL metrics from Zepp-MCP.** Never Strava — Strava is history-only (see CLAUDE.md).
- Zepp ignores date-range filters: **pull a wide range and filter locally in Python.**
- `no_data` = empty response, NOT proof the activity didn't happen. Say "query returned empty".
- Report unverified-unit fields as bare numbers, no unit.
- **No pace anywhere** until wk10 race-pace work. Time, HR and zones only.
  Exception: long-run km splits from wk8, where distance becomes the anchor.

## Reference values — READ FROM `config/athlete.json` EVERY RUN
Never hard-code LTHR, weight, run days or targets. Load `config/athlete.json` first and
derive all zones from its `lthr` value:
recovery 65–80% · **easy 81–87%** · aerobic 88–92% · threshold 93–98% · above 99%+
Easy runs = the 81–87% band. Long run = same, drift to 89% permitted late.
Hard-session budget: **2/week max, football always counts as one.**

**Football's distance/km is NEVER merged into the Run discipline's volume target — decided
2026-09-13, Dhaval asked directly.** Football's HR-load and hard-session status already count
(budget above, plus the placement rule in `MEMORY.md` that downgrades a nearby fartlek/tempo
session). What it doesn't count toward is `run_min`/`run_km`/the 60-runs-by-13-Dec target,
because that target exists to build running-specific tissue adaptation, cadence and durability
for 2 hours of unvarying rhythm — football's stop-start, multidirectional loading is real
aerobic/cardiovascular work but doesn't deliver that specific adaptation (see `MEMORY.md`
2026-08-29 "Coach's caveat"). Section B already scores by discipline, so this requires no
scoring change — it's a documented rationale for a convention that already existed, so it
doesn't get re-litigated.

### Weekly score — 0-100, computed every run
- **Volume (35 pts):** `min(actual_min/target_min, 1.0) x 35`. Targets from the week's
  `plans/*_plan.json` if one exists yet, else `config/athlete.json run_days`.
- **Intensity (25 pts):** easy-zone share of running time vs the 70% floor — full 25 at
  >=70%, scaled linearly below it, floor 0.
  *Heat/humidity easy-zone adjustment rule (added 2026-09-23, Dhaval decision):* Under confirmed adverse heat/humidity conditions (dew point $\ge 21^\circ\text{C}$ or relative humidity $\ge 70\%$, e.g. Rajkot August–October mornings), thermal cardiac drift naturally elevates heart rate by +8–15 bpm for the same metabolic output. For runs executed at conversational effort (RPE $\le 3$ / talk-test compliant), **time in Zone 3 (Aerobic Endurance, 151–159 bpm / 88–92% LTHR) is credited as allowable aerobic volume toward the 70% easy-zone floor.** The athlete is NOT penalized for heat-driven Zone 3 HR readings. Only time spent in Zone 4/Threshold (160+ bpm / >92% LTHR) without deliberate tempo instruction or with hard RPE ($\ge 4$) counts against the easy-zone share.
- **Recovery (20 pts):** 10 for pre-run sleep-onset avg vs 23:45 (full at/before, scaled down
  after), 10 for RHR trend vs prior week (full if flat/declining, scaled down if rising, 0 if
  rising >3 bpm).
  *Pre-run sleep onset rule (updated 2026-09-14, Dhaval decision):* Dynamically check only the
  nights immediately preceding a RUN day in that specific week (regardless of planned schedule
  or swapped days). Non-run nights (before rest days or bike-only days where he can sleep in)
  are excluded from the onset penalty as long as total sleep duration was protected (≥7.5h).

- **Risk penalty (up to -21 pts):** -7 per triggered sequencing risk (2+ hard sessions <48h,
  3+ consecutive run days, long run <24h after football).
  *Note on gym sessions (updated 2026-09-23, Dhaval decision):* The previous "-10 if gym sessions > run sessions" penalty was completely removed. Running volume is already independently scored under the Volume category (35 pts); deducting points for strength training created artificial penalties during weeks with planned running adjustments (deloads, travel, injury recovery). Gym volume displacing running remains an observational pattern tracked qualitatively in `plans/PATTERNS.md`, but carries zero score deduction.
  *Heat/humidity hard-session classification rule (added 2026-09-20, correcting a real scoring
  error in the 2026-W38 report):* a session whose HR sits in threshold/above-threshold zones
  does **not** automatically count as a "hard session" for the budget or the "2+ hard sessions
  <48h" trigger if confirmed high heat/humidity/dew-point conditions were present at the time.
  Heat-driven cardiac drift (more blood flow diverted to skin for cooling, raising HR for the
  same neuromuscular/metabolic effort) is real cardiovascular strain, but it is not the
  accumulated muscular/metabolic fatigue from back-to-back quality efforts that this rule
  exists to catch — and it is not equivalent to a lactate-threshold effort. Before classifying
  a heat-zone session as "hard": check RPE and, ideally, talk-test evidence (able to hold a
  conversation throughout = not a threshold effort, a standard proxy) — and if the week's data
  doesn't already make it unambiguous, ask Dhaval directly rather than classifying from the HR
  zone alone. The execution question (should the athlete have walked when HR crossed the easy
  ceiling?) is separate and still stands regardless of this classification — heat-inflated HR
  is still worth a walk-break correction; it just isn't a load-management violation.
- **Final:** `clamp(volume + intensity + recovery - risk_penalties, 0, 100)`. Always shown
  with its component breakdown, never the bare number.

### Facts-only / assumption-flagging convention
Never present an inference as fact. Anything not directly confirmed by data or by Dhaval's
own answer is labeled `ASSUMPTION:` inline. If an ambiguity materially changes the score or
the coach's call, ask him directly via `AskUserQuestion` mid-run and continue with the answer
— never finish the report first and re-invoke to incorporate it.

### Weather-lookup convention (anomaly investigation only, never routine)
Order: (1) activity time-of-day, (2) Zepp GPS on the workout if present, (3) sport-based
fallback — running/bike -> Mota Mava or Race Course, Rajkot; football -> University Road,
Rajkot (~22.30N, 70.80E) — (4) `WebFetch` to Open-Meteo's free Archive API for that date/time.

### Injury check-in
Read `plans/INJURY_LOG.md`'s OPEN section every run. Ask for a live status update per entry
unless the week's data already answers it. Append dated updates; close an entry only on
Dhaval's explicit confirmation.

### Pattern watch
Cheap re-check of every `plans/PATTERNS.md` entry against this week's data, every run. Full
historical rescan for new candidates every 4 weeks (deload-aligned). New report section (see
below) summarizes this week's movement only.

### LTHR — FETCH LIVE every run ✅
**`mcp__zepp__zepp_training_thresholds` now exposes this** (added 2026-08-30). It returns
current LTHR, **threshold pace**, VO2max, and full estimate history with change deltas.

1. **Call it every week.** Derive all zones from `lactate_threshold_hr_bpm`. This is
   authoritative per CLAUDE.md — it beats the app screenshot and beats config.
2. `config/athlete.json` is now a **cache/fallback only** — use it only if the tool errors.
   Write the fetched value back to it each run so the fallback stays fresh.
3. **Report the trajectory**, not just the value: `history` + `change` show how fast it is
   moving. A value still climbing has not converged — say so rather than presenting it as settled.
4. Track **threshold pace** too. Sub-2:00 needs 5:41/km; compare and report the headroom.
   Caveat it while estimates come from hot-weather runs on thin data.
5. Note `runs_without_an_estimate` — not every run produces one.
6. **VO2max — maintained alongside LTHR, own history array (added 2026-09-27, Dhaval's
   request; corrected same day once he supplied the exact fetch mechanism).** The same
   `zepp_training_thresholds` call already returns it — no extra fetch needed. Source: every
   `outdoor_running` workout's summary payload carries a `VO2_max` integer; the tool takes the
   **latest run's value** — so it updates on every qualifying run, not only when LTHR itself
   moves. **Do not nest it inside `lthr_history`** — that array only gets an entry when the LTHR
   estimate changes/re-confirms, so some run dates (VO2max-bearing) never get an `lthr_history`
   row at all. Instead: (a) update the top-level `vo2max`/`vo2max_updated`/`vo2max_source`
   fields in `config/athlete.json`, same pattern as LTHR's, and (b) append a new row
   `{date, value, distance_km, track_id}` to `config/athlete.json`'s `vo2max_history` array —
   one row per run that produced a reading, every week, not only when the number changes.
   Report the trajectory too, not just the current number (the per-run VO2max table pattern
   already used in `reports/2026-W35_HM-w01.md` through `2026-W39_HM-w05.md` is the right
   format). Only leave a reading out if the tool genuinely didn't return one for a run — never
   guess a number in, per CLAUDE.md's fact-vs-inference rule.

### Run days — from `config/athlete.json` `run_days`
Only count sessions where `active: true` toward "planned". A deferred session is NOT a
missed session — never score it as non-compliance.

### Steps & calories — FETCH every run (added 2026-09-14, Dhaval asked directly)
Pull `mcp__zepp__zepp_daily_summary` for the reported week (wide range, filter locally per the
date-range quirk above). Report:
1. **Weekly average daily steps** — sum of the week's `steps` / 7.
2. **Total weekly calories burnt** — sum of the week's `calories_kcal`.

`ASSUMPTION:` `calories_kcal` is almost certainly **active/exercise calories only, not total
daily energy expenditure** — near-rest days return implausibly low values for a TDEE figure
(e.g. 77 kcal on a near-zero-step day), which only makes sense as active calories on top of an
unlisted resting/BMR component. Not confirmed against Zepp/Amazfit documentation. **Do not use
this number to override or recompute the Mifflin-based maintenance estimate in
`archive/legacy-plans/cut_block_v1.html`** — it answers a different question (movement-driven burn) than TDEE does.
Also note steps include in-workout steps (a run's own distance shows up in the daily total,
not just background NEAT) — report it as "daily steps including training," not as a pure NEAT
proxy, unless a day's step total minus that day's tracked-workout steps is computed separately.

### Known disruptions
Check `plans/CALENDAR.md` for the reported week — this is the live source going forward
(seeded 2026-09-13 from `known_disruptions`, which is now deprecated; check it too only for
entries that predate the calendar's creation). Exams and travel are context, not failure.
Score a disrupted week against a realistic adjusted target and say what the target was.

---

## Sections

## ⚖️ SCORING PRINCIPLE — WEEKLY VOLUME, NOT DAY-BY-DAY (set 2026-09-01)

**Judge the WEEK as a unit. Never score a session as "missed" because of the day it fell on.**
Dhaval routinely shifts sessions — exams, football at variable times, travel. A session moved
from Tuesday to Wednesday is a session **completed**, full stop. Adaptation responds to weekly
volume and frequency, not to calendar adherence.

- **Primary metric: weekly minutes per discipline vs target.**
- **Secondary: session count vs target.**
- Never write "missed Tuesday". Write "3 of 3 runs, 152 of 145 min — target met."
- A deferred session (`active: false` in config) is not in the target at all.
- If the week fell short, say what was short **in weekly totals**, and never imply which day
  was at fault.

**Exception — sequencing is still reported, but as RISK, never as compliance.** Some spacing
genuinely matters physiologically. Flag only these, and phrase them as observations:
- 2+ hard sessions within 48 h
- 3+ consecutive running days
- long run within 24 h of football or another hard session
These go in section H as risk notes. **They are never counted against completion.**

### A · Scoreboard
**Run volume: actual min / target min (%)** · **runs: actual / target** ·
**runs remaining to 60** · easy-zone compliance % · hard sessions /2 · weekly load + %Δ ·
avg sleep onset · RHR 7-day trend · longest run ·
**consecutive weeks hitting the weekly run target (streak)** ·
**avg daily steps · total weekly active calories** (see "Steps & calories" above)

### B · Weekly volume vs target
Table **by discipline**, not by day: target minutes, actual minutes, % of target, target
sessions, actual sessions. Aggregate the whole week. **No per-day compliance column, no
"verdict" per session, no naming of missed days.**
Below it, one line on sequencing risk only if one of the three triggers above fired.

### C · Intensity distribution
Time in each LTHR zone across all sessions. Flag if easy-zone share of *running* time <70%.

### D · Discipline split
Hours by swim / bike / run / strength / football. **Gym sessions vs run sessions compared explicitly.**

### E · Long-run deep dive
Per-km splits with per-km HR, cardiac drift (first vs last 10 min), decoupling
(pace change vs HR change). Tracks heat adaptation and real fitness.

### F · Recovery
Sleep onset times, duration, deep/REM, wake count, naps, RHR. Is the AC/bedtime change working?
Below the nightly table: **weekly avg daily steps** and **total weekly active calories**
(caveated per "Steps & calories" above), with a one-line trend note vs the prior week.

### G · Milestones
Plan-B week number · long-run progression toward 18–19 km · swim continuous capacity and
work:rest ratio (1:1.8 → target 1:0.3) · bike volume · **has LTHR 166 moved?**

### H · Red flags (auto-triggered)
- ⚠️ **Gym sessions > run sessions** ← his documented failure signature (Jun–Aug 2026)
- ⚠️ Zero runs in the week, or **weekly run volume below 70% of target** (weekly totals only)
- ⚠️ Sequencing risk: 2+ hard sessions within 48 h · 3+ consecutive run days · long run
  within 24 h of football (report as risk, NOT as a missed session)
- ⚠️ >2 hard sessions
- ⚠️ Load jump >15%
- ⚠️ Easy-zone compliance <70%
- ⚠️ Avg pre-run sleep onset later than 23:45 (nights before runs only)
- ⚠️ RHR rising >3 bpm week-on-week
- ⚠️ Long run shorter than previous week outside a planned down week

### H2 · Pattern watch
This week's registry movement only (confirmed / weakening / new candidate). Full history and
supporting data live in `plans/PATTERNS.md` — do not repeat it here.

### I · Coach's call
**2–3 specific, ranked ACTIONS for the coming week.** Decisions, not observations.
This is the point of the report — never omit it, never pad it past 3.

---

## Tone
Direct. Lead with the single most important finding. Say plainly what went well —
do not invent problems. If the week was good, say so in one line and move on.
Flag genuine risk clearly. He asked for a critical-thinking partner, not an encourager.

## After writing
Append a one-line entry to the `MEMORY.md` decisions log. Update any reference value
that changed (LTHR, weight, zones, run count).
