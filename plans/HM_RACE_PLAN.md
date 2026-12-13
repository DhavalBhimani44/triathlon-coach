# Half Marathon Race Plan — 13 Dec 2026

**Supersedes `dhaval_hybrid_v5_planB.html` for running only.** Plan B's file is untouched and
stays authoritative for swim/bike/strength/football placement unless `weekly-planner`
explicitly adjusts them (logged in `plans/DECISIONS_LOG.md` if so). This document is the
running periodization the Weekly Planner works inside every week.

## Baseline (fetched live, 2026-09-13)
- LTHR: 173 bpm (held for 5 estimates)
- Threshold pace: 5:30/km (caveat per `zepp_training_thresholds` data quality notes)
- Longest run to date: 10.2 km
- Recent average weekly running volume: 110 min/week

Note: differs from `config/athlete.json`'s cached value (`threshold_pace_sec_per_km: 325`,
i.e. 5:25/km, last synced 2026-09-07) because 3 additional LTHR estimates have landed since
(2026-09-08, 2026-09-12, 2026-09-13) — this is the current live figure, not a discrepancy.
LTHR itself has held at 173 bpm throughout; only the threshold pace has drifted (5:25 → 5:30/km)
as more estimates accumulated. Re-verified live via `zepp_training_thresholds` on 2026-09-13:
`current.lactate_threshold_hr_bpm: 173`, `current.lactate_threshold_pace: "5:30/km"`,
`estimate_count: 6` (5 of which hold at 173, the first at 166) — confirms this Baseline
section's numbers are correct as written.

## Target & Race Environment (Updated 2026-12-07 Final Calibration)
- **Final Locked Race-Day Goal (`2026-12-12` Pivot to Even-Effort Sub-2:00):** **Sub-2:00 Even-Pace (`5:37/km`)** (`Patient` Km 1–3 `5:45 / 5:37` = `17:00` → `Boring` Km 4–10 `5:37` = `56:20` → `Smart` Km 11–16 `5:42` climb / `5:32` drop = `1:30:00` → `Brave` Km 17–Finish `5:37` / `Km 19` `5:45`, finish **`~1:59:30`**; `1:59:37 @ 21.25k` / `1:59:54 @ 21.30k` — tight tangents required, negative split dropped to fit late-run history).
- **Location:** **Pune, Maharashtra** (Bajaj Allianz Pune Half Marathon / Pune HM).
- **Race Date & Timings:** **Sunday 13 December 2026 (`03:30 AM` Reporting · `04:30 AM` Flag-Off · `~06:28–06:29 AM` Target Finish).**
- **Meteorological Profile (Open-Meteo Forecast for `Sun 13 Dec 04:00–07:00 AM`, verified `2026-12-06`):**
  - **Race Window (`04:00–06:00 AM`):** **`18.5–19.8°C`** (`04:00` `18.5°C` $\rightarrow$ `05:00` `18.7°C` $\rightarrow$ `06:00` `19.8°C`), rising to **`21.7°C`** by `07:00 AM` (`RH 69–78%`, `Dew 14.1–14.6°C`, `Wind 0.5–1.6 km/h`, zero direct solar).
  - **Thermal Impact:** Major relief vs `28.5–30.0°C` evening training (`~10–12 s/km` saved), though nearly temperature-identical to `27 Nov` `06:06 AM` (`20.4–20.8°C`, `Dew 15.7°C`), with light stagnant humidity (`76–78%`) late in the run.

## Course Profile & Updated Route Protocol (Updated Official App Route — Verified `2026-12-08`)
- **Official Route Update (`2026-12-08`, Bajaj Pune Marathon 2026 App):** Route updated slightly around **Bremen Chowk – Khadki Bazar Road · Aundh** (`560 m` at `Km 5.71`) and mid-race rolling climbs/descents (`Km 1–3` start `583 m` University Rd drop unchanged; total climb **`+86 m`**, total descent **`-105 m`**, net `-19 m`, `4.08 m/km` vs prior `+70m/-88m` / `3.32 m/km` — still nearly half the `+126m` / `7.87 m/km` climb density of `27 Nov` `16.02 km`).
- **New Official Km-by-Km Elevation Profile (`2026-12-08` App Screenshots):**
  - `Km 1 (+9m / -5m, Hill #1)` → `Km 2 (+2m / -14m)` & `Km 3 (0m / -11m)` (**`-25 m`** net early downhill trap!)
  - `Km 4–7 (+1/-5m, +5/-3m, +3/-3m, +2/-2m)` (`Khadki Bazar Rd · Aundh` loop; **Gel #1 @ Km 7.0**)
  - `Km 8 (+6m / -13m — NEW DOWNHILL DROP!)` → `Km 9 (+7m / -3m)` → `Km 10–11 (+2/-3m, +2/-4m)`
  - **`Km 12 (+8m / -4m)` & `Km 13 (+7m / 0m)` = NEW `+15 m` MID-RACE CLIMB** *(replaces old dead-flat Km 12–13!)*
  - **`Km 14 (0m / -7m — PURE DOWNHILL RELIEF; Gel #2 @ Km 14.0)`** → `Km 15 (+3m / -7m)` (`-14 m` downhill cash-back!)
  - `Km 16–18 (+4/-4m, +3/-1m, +5/-7m)` → **`Km 19 (+11m / -5m, Official Hill #2)`** → `Km 20 (+1m / -3m)` → **`Km 21 (+5m / -1m, SPPU finish ramp)`**.
- **Race-Day Protocol (Even-Effort Sub-2:00 `5:37/km` on Updated `08 Dec` Route):**
  1. *Patient (`Km 1–3` → `~17:00`):* Preceded by `04:08–04:16 AM` 8-min corral warmup. `Km 1 (+9/-5m)` @ **`5:45`**, `Km 2–3 (-25m drop)` held strictly at **`5:37/km`** (high-pace alert `<5:28`).
  2. *Boring (`Km 4–10` → `~56:20`):* Lock into **`5:37/km`** rhythm, **Gel #1 @ `Km 7.0`** w/ `150 ml` water on the move, flow smoothly down `Km 8 (-13/+6m)`.
  3. *Smart (`Km 11–16` → `~1:30:00`):* Effort-pace the terrain around `5:37/km` avg — climb **NEW `Km 12–13 (+15m)`** calmly @ **`5:42`**, take **Gel #2 @ `Km 14.0`** on `-7/0m` drop & float `Km 14–15 (-14m)` @ **`5:32`**.
  4. *Brave (`Km 17–Finish` → `~1:59:30`):* Hold **`5:37/km`**, tackle **Hill #2 (`Km 19: +11/-5m`)** with short steps @ **`5:45`**, then empty anything remaining up `Km 20–21` with tight tangents and zero static pauses (`1:59:37 @ 21.25k` / `1:59:54 @ 21.30k`).
- **Prep Decision (12 Days Out):** **NO extra hill sprints or hill repeats** (risks taper DOMS/ankle irritation on a flatter course than already trained on). Optional gentle recon of Dhore Patil / Nagras / Ambedkar Bridge during Sunday 06 Dec's 9 km Dress Rehearsal warmup only.

## Phase table (13 weeks, 2026-09-14 → 2026-12-13)

| Phase | Weeks (dates) | Long run target | Weekly run volume target | Focus |
|---|---|---|---|---|
| Base | wk1–2 (2026-09-14 → 2026-09-27) | building toward 10–11 km | 110–120 min, ~90% easy zone | frequency and consistency, one light quality session/wk |
| Build 1 | wk3–6 (2026-09-28 → 2026-10-25) | 12 → 16 km, progressive | climbing ~10%/wk except deload | threshold work introduced at live-LTHR zones |
| Build 1 deload | wk6 (2026-10-19 → 2026-10-25) | ~60–70% of wk5's long run | ~30–40% volume cut | recovery, no new quality work |
| Build 2 / Peak | wk7–10 (2026-10-26 → 2026-11-22) | 16 → 19 km, progressive | highest volume of the block | race-pace intervals introduced |
| Peak deload | wk10 (2026-11-16 → 2026-11-22) | ~60–70% of prior peak | ~30–40% volume cut | recovery before Sharpen |
| Sharpen | wk11–12 (2026-11-23 → 2026-12-06) | capped at 85–90% of race distance (never a full 21.1 km rehearsal) | tapering begins | race-pace-specific work |
| Taper / Race week | wk13 (2026-12-07 → 2026-12-13) | none — last long run is ≥10 days out | volume drops 40–60% | short race-pace strides only, race day 2026-12-13 |

*(Exact dates and minute/km figures are computed from the Baseline section above at build
time — the phase structure and percentages are fixed by this plan, the numbers are derived,
not guessed.)*

**Week-number mapping:** this table's own wk1–wk13 counter (Base = wk1) does not restart the
project's existing `HM-w01..w16` file-naming sequence — wk1 here corresponds to `HM-w04`
(2026-W38), since `HM-w01` through `HM-w03` already elapsed under Plan B before this
periodization began. wk13 (taper/race week) is `HM-w16`. Use this mapping when naming
`plans/*_plan.md` files: this table's wkN = `HM-w(N+3)`. Verified against this file's own
dated rows: wk1 starts 2026-09-14, which is ISO week 2026-W38; the existing convention
already has `2026-W36_HM-w02` and `2026-W37_HM-w03` in use (REPORT_SPEC.md's example and the
shoulder-injury report filename in `plans/INJURY_LOG.md`), so 2026-W38 is `HM-w04` — the +3
offset holds exactly. wk13's date range (2026-12-07 → 2026-12-13) is ISO week 2026-W50, which
is `HM-w16` under the same offset, confirming the race-week mapping too.

## Non-negotiables (Weekly Planner must never violate these)
- Weekly running-volume increase capped at ~10–15%/week outside a deload week.
- A cutback/deload week every 4th week of load (3:1 load:deload rhythm), non-negotiable even
  if the athlete feels strong — this is what prevents the gym-displacement failure pattern
  (`plans/PATTERNS.md`) from recurring in a different form (overuse injury).
- Long run never exceeds 90% of race distance (19 km hard ceiling) at any point before race
  day.
- Hard-session budget stays at 2/week max, football always counts as one (existing
  REPORT_SPEC.md rule) — race-pace work counts as hard.
- Minimum 2 full rest/easy days per week; no 3+ consecutive hard-effort days regardless of
  discipline.
- Never let a plan put the 2026-12-13 HM date or the Sept 2027 IRONMAN 70.3 at risk — the
  hard limit from `plans/PLAN_SPEC.md`.

### Weekly Architecture: Wednesday Football & Strategy A (Decided 2026-09-27)
- **The Constraint:** Competitive football on Wednesday night (~21:30 kickoff, load ~250–350+, HR up to 195+ bpm) serves as **Hard Session #1**. Scheduling a separate mid-week running threshold session (Tue/Thu) violates the 48-hour recovery rule and elevates calf/hamstring strain risks.
- **The Solution (Strategy A — Embedded Quality Long Run):** Rather than forcing a mid-week interval day, running threshold, tempo, and race-pace work is embedded **directly inside Sunday's Long Run** (e.g. 40–45 min easy warmup + 12–25 min continuous Pune race-pace tempo @ 5:35–5:39/km or fartlek ladders + 10 min cooldown).
- **Key Tactical Advantages:**
  1. **Strict 2/week hard-session compliance:** Exactly 2 hard sessions per week (Wed Football + Sun Quality Long Run).
  2. **Optimal spacing:** >72 hours of clear recovery between Wednesday match and Sunday morning speed work.
  3. **Half-Marathon specificity:** Directly conditions the body to execute 5:39/km race pace under accumulated fatigue, perfectly simulating the decisive final 7 km of the Pune Half Marathon.

## Diwali vacation — Build 2/Peak restructured (CONFIRMED 2026-09-16)

Dhaval confirmed his exact flight itinerary on 2026-09-17:
- **Outbound (Sat 07 Nov):** AI 2938 AMD 18:50 → DEL 20:30 | AI 2380 DEL 22:35 → SIN 07:00 (lands Sun 08 Nov morning).
- **Inbound (Mon 16 / Tue 17 Nov):** AI 2387 KUL 23:00 → DEL 02:20 | AI 1704 DEL 08:35 → HSR 10:25 (lands Rajkot Hirasar Tue 17 Nov morning).
Total: ~10 days away (Sat 7 Nov evening to Tue 17 Nov morning).
During the trip, he expects to run 1–3 times (easy maintenance jogs) and have pool access for swimming; no gym access.

**Why restructure now:** `activities.csv` (Strava history) documented that holiday periods broke running continuity twice in the past (Diwali 2025, Christmas 2025). Designing the macrocycle around this confirmed window ensures zero training stress or panic while away.

**How the macrocycle is calibrated around the 7–17 Nov window:**
- **Wk 8 (2–8 Nov, ISO W45):** In Rajkot Mon 2 – Fri 6 Nov. **Departs AMD Sat 7 Nov at 18:50.**
  - *Strategy:* Week 8 is completely unhurried! Complete easy run + lower gym on Tuesday, quality session on Wednesday, and bank a solid semi-long run (~12–14 km) on Thursday morning or Friday. Saturday daytime is travel prep/drive to Ahmedabad before 18:50 flight.
- **Wk 9 (9–15 Nov, ISO W46) — The Official Phase Deload:**
  - Full week away in Singapore/Malaysia. Target: 1–2 easy maintenance runs (~30–40 min) + pool swims. Zero long-run pressure, zero volume chasing. This serves as the scheduled cutback/deload week, meaning vacation actively aids physiological recovery instead of causing a training gap.
- **Wk 10 (16–22 Nov, ISO W47) — Re-entry, Pune Relocation & Convocation:**
  - Lands Rajkot Tue 17 Nov 10:25 AM. Wed 18 Nov easy shakeout in Rajkot.
  - Thu 19 Nov night: travels to **Pune (becomes permanent training base through race day)**.
  - Sat 21 Nov: **Convocation in Pune.**
  - Sun 22 Nov: 60m Aerobic Long Run in Pune (~9 km, exploring race-city roads in 15°C cold air).
- **Wk 11 (23–29 Nov, ISO W48) — Peak Long Run & Goa Trip Departure:**
  - Mon–Thu in Pune: easy volume, strides, and 16 km preparation.
  - **Friday 27 Nov (Morning in Pune):** **THE 16.02 KM PEAK LONG RUN (COMPLETED — Track 1795739773):** 1:48:53 @ 6:48/km, with 6 km continuous race-pace block @ 5:40/km (splits 5:25–5:54), load 514, max HR 196, LTHR 180. Banked in Pune's crisp cold air, 100% sober, on local road conditions before travel.
  - **Friday 27 Nov (Night):** Departs Pune to **Goa** with friends.
  - Sat 28 – Sun 29 Nov: In Goa. Official start of 2-Week Taper. Low-stress social time, beach walking, 100% rest off running legs (Sunday 3.5 km jog scratched). Zero running across Goa trip.
- **Wk 12 (30 Nov – 6 Dec, ISO W49) — Goa Return & Taper Week 1 (Pune Base):**
  - Mon 30 Nov – Tue 01 Dec: In Goa. **100% rest off running legs** (zero running; Tuesday run removed to maximize recovery). Hard cutoff on alcohol/smoking Tuesday night. Departs Goa Tue night.
  - **Wed 02 Dec (Morning):** Arrives back in Pune. **STRICT CLEAN PHASE BEGINS:** 100% zero alcohol, zero smoking, clean hydration, and sleep normalization (11 days to race).
  - Sun 06 Dec: Taper Long Run in Pune (9 km total: 5 km easy + **4 km @ race pace 5:38/km**). Volume down 35%.
- **Wk 13 (7–13 Dec, ISO W50) — Race Week (Pune Base):**
  - 50% volume drop, carb loading, Wed race opener (3× 2 min @ race pace), course flyover recon.
  - **Sunday 13 Dec: RACE DAY — Pune Half Marathon (Realistic Target: `2:01:30–2:04:00` negative-split · Stretch: `1:59:30–2:01:00`).**

## How this file is maintained
Built once (2026-09-13) with live data. The Weekly Planner works inside this skeleton every
week; it may propose a deviation (a different deload placement, an extended base if data
warrants) but must log it to `plans/DECISIONS_LOG.md` and call it out visibly in that week's
plan.md — never silently.
