# Pattern Registry

Living registry of cross-discipline patterns — the recurring effects a coach would eventually
notice by feel, made explicit and tracked. Most confident first.

## Confirmed

### Gym volume displaces running volume
- **Disciplines:** strength training, running
- **First noticed:** 2026-08-29 analysis of Strava history; formally logged 2026-09-05.
- **Confidence:** confirmed
- **Supporting data:** Last run before the gap: 21 Jun 2026. Weight training began in Strava
  22 Jun 2026 — 40 sessions in the next 10 weeks (~4/wk). Zero runs for 48 days; two runs in
  the following 10 weeks. Fitness peaked Feb 2026 (14 km @ 6:06/km) and declined through the
  gym block. Full derivation: `MEMORY.md` §4c.
- **Planning implication:** this is the documented failure signature (REPORT_SPEC.md §H red
  flag: "gym sessions > run sessions"). Weekly Planner must never let a week's gym session
  count exceed its run session count without an explicit, logged reason (e.g. an injury
  restriction routing volume away from running).
- **Re-test log:** 2026-10-04 (W40) — did not fire: 3 strength sessions per Dhaval (1 Zepp-recorded,
  Gym B and Gym C unrecorded on the watch; corrected from a first-pass count of 1) vs 4 runs, running
  minutes 197.7 vs recorded strength 64.1, no upper-body sessions in the record (orthopaedic freeze).
  Unchanged, still confirmed as a historical pattern. The margin is 4 vs 3, thinner than first reported.
- **Re-test log:** 2026-12-20 (W51) — fired nominally on count (`2` strength vs `1` run), driven intentionally by post-HM `845`-load running freeze (`Mon–Fri`) and Sun `20 Dec` URI/levocetirizine long-run veto rather than gym displacing prescribed runs (`83 min` Z2 cycling also executed). Remains historical Confirmed pattern; monitor cleanly as `W52` restores `4` runs vs `3` gym.

## Suspected

### Holiday/festival travel periods coincide with extended running gaps
- **Disciplines:** running
- **First noticed:** 2026-09-13, reading `activities.csv` (Strava history) in full while planning
  around the Diwali 2026 vacation.
- **Confidence:** suspected (2 supporting windows, both from before the current coaching
  relationship and before HR data existed — see caveat below).
- **Supporting data:** (1) **41-day gap, 21 Sep 2025 → 1 Nov 2025** — zero logged runs, with
  Diwali 2025 (~20–21 Oct) sitting in the middle of the window; the return run is literally
  titled "Easing back in". (2) **28-day gap, 7 Dec 2025 → 4 Jan 2026** — spans Christmas/New
  Year. **Caveat, stated plainly: an empty Strava window is not proof he was traveling or
  resting the whole time** — same evidentiary limit as Zepp's `no_data`. It is evidence that
  *something* about that calendar period broke his running, twice, in two different holiday
  windows a year apart.
- **Planning implication:** treat any festival/holiday travel window as a real risk to running
  continuity by default, not just a logistics inconvenience — plan a floor proactively (bank a
  run pre-departure, set an explicit minimum during, protect the return week from a fresh
  volume jump) rather than leaving it to chance. Directly informed the Diwali 2026 restructuring
  in `plans/HM_RACE_PLAN.md`. The Sep 2026 exam+vacation week (1 run banked out of a fully
  compromised week) is the one data point so far of this *not* recurring under active coaching —
  worth another confirming or disconfirming data point before promoting to Confirmed.
- **Re-test log:** 2026-10-04 (W40) — not testable, no holiday/festival window in play. The
  2026-09-25/26 dMAT travel (W39) is the most recent countering data point (running resumed
  immediately). The next genuine test is the Diwali trip, 7-17 Nov. Unchanged.

## Candidates (unpromoted, observed 2026-10-04 / W40 — held for the full rescan at the Build 1 deload, HM-w09 / W43; follow-up update same day added #6)

Observations from one or two weeks of data only; not yet registry entries. The Weekly Analyst
re-tests these at the rescan and promotes to Suspected, or drops them.

1. **Run mornings carry the short nights.** W40: the four pre-run nights averaged 5.9 h
   (355 min); the three non-run nights averaged 8.0 h (482 min). Onset 00:13 / 00:39 / 01:11 on
   three run nights; the fourth (22:55) was the earliest night of the week. Recovery-rhythm
   candidate; ties to the late-onset finding in `MEMORY.md` §5b.
   - **2026-12-27 (W52 strong confirmation):** All 7 nights started past midnight (`00:12–01:22`). The 4 pre-run nights (`Mon 358m`, `Wed 366m`, `Sat 443m`, `Sun 287m`) averaged **`363.5m` (`6h 04m`, onset `00:55 AM`)**, vs non-run nights (`Tue 470m`, `Thu 431m`, `Fri 519m`) averaging **`473.3m` (`7h 53m`)** — a **`1h 50m` shortfall before runs**, including `4h 47m` right before the `174`-Load Sunday Brick. **Candidate for promotion to Confirmed at the next rescan.**
2. **Early HR hump on long runs.** Both long runs on record with this structure (W39, W40) show
   km 3 as the highest-HR km (165.3, 165.5), minutes ~5-25 at ~95-97% LTHR, then HR settling
   ~10 bpm lower at similar effort. 2 of 2.
3. **Start time vs thermal drift.** W40: 06:07 start (0-39 W/m² solar) drift -1.8 bpm over 81.6
   min; 07:30-07:36 starts (41-222 W/m²) drift +18.6 and +22.4 bpm over 36-39 min; dew point
   22-24 °C on all four. Confounded by run length and by the Sunday run being the prescribed
   long run; needs more weeks.
4. **High HR at RPE 1 on easy runs.** Seen repeatedly since 13 Sep (previously read as RPE
   compression); W40's Tue and Sat now carry a competing athlete-reported explanation (optical
   sensor glitch), which the streams neither confirm nor rule out. A chest-strap reference run
   would separate sensor error, RPE compression and thermal drift. Keep unpromoted until then.
5. **Weekly running-minutes jumps cluster with illness/complaint weeks.** W40: +38.7% minutes,
   a fever day and a lower-back/hip-flexor complaint in the same week (both since reported cleared by
   Dhaval, 2026-10-04); RHR up two weeks running (53.6 → 56.2 → 57.0). One week of evidence,
   causation unknown — logged so it is checked when the next build step lands.
   - **2026-12-20 (W51 post-HM follow-up):** Following `W50`'s `845`-load Pune HM (`+67` peak load spike) and `00:50–02:09` late bedtimes Tue/Thu/Fri, a `3–4` day blocked nose pushed RHR `53 → 60 → 60 bpm` (`18–19 Dec`) before `23:25` sleep (`10h 11m`) cooled RHR to `57 bpm`. Confirms protecting post-midnight sleep immunity during high-strain weeks.
6. **Leg cramping at race-pace effort.** W40 long run (Sun 4 Oct): per Dhaval, his legs cramped when
   he tried race-pace effort; he held it for only a few minutes, cut the efforts short, was back at
   easy effort within 0.5-1 km and reports no cramps since. One event; **cause not established** (not
   attributed to heat, electrolytes or fatigue; dew point was 22-24 °C on all four W40 runs, context
   only); Zepp has no measure of cramping, so this rests on his report. Logged because it bears
   directly on race-day execution (race pace for ~2 h). Re-test: does cramping recur at race-pace
   effort in W41+ quality sessions, and in what conditions; the rescan also checks the minute-40
   fuel question (unanswered).
   - **2026-12-13 (PUNE HM, race day): RECURRED, much more severe.** Left calf cramp at Km 15, then
     both calves and both hamstrings at Km 19 (Dhaval's report). Zepp (Track 1797116796): HR 189 by
     Km 2, 186–193 from Km 2–18 at 5:36–6:06/km, 90.5% of the race above 178 bpm. Pace was already
     falling from Km 9 (6:03) before any cramp; cadence fell 160 → 148 by Km 15. **Second event, both
     at race-pace effort beyond trained duration** (longest prior run 16.02 km). Leading hypothesis
     (Schwellnus, BJSM 2009, already in MEMORY 2026-10-04): neuromuscular fatigue from running
     faster/longer than conditioned. Electrolytes not ruled out (gel/fluid intake unconfirmed).
     **Candidate for promotion to confirmed at the next rescan.**

## Retired

*(none yet)*

## How this file is maintained
- **Weekly Analyst** re-tests every existing entry against each week's new data (cheap check,
  every run) and does a full historical rescan (wider Zepp pull + past `reports/`) every 4
  weeks, aligned to the periodization's deload cadence, to surface new candidates without
  paying that cost weekly.
- Entries move `suspected` → `confirmed` as more data accumulates, or → `retired` if later
  data contradicts them. Retired entries are kept (not deleted) with a note on why.
