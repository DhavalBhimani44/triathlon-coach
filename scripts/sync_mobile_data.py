#!/usr/bin/env python3
"""Regenerates mobile/data.js from live config/athlete.json and active plans/*.json.

Run automatically in GitHub Actions on every push to `main` and locally whenever
Zepp stats (`vo2max`, `lthr`, `weight_kg`, `runs_completed_on_watch`) or weekly
plans change. Strictly read-only presentation data (zero user auth/logging).
"""

from __future__ import annotations

import glob
import hashlib
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATHLETE_PATH = ROOT / "config" / "athlete.json"
OUT_PATH = ROOT / "mobile" / "data.js"
INDEX_PATH = ROOT / "mobile" / "index.html"


def sec_to_pace(sec: int | float | None) -> str:
    if not sec:
        return "-"
    s = int(round(sec))
    return f"{s // 60}:{s % 60:02d}/km"


def find_latest_plan() -> tuple[str | None, dict | None]:
    files = sorted(glob.glob(str(ROOT / "plans" / "202*-W*_plan.json")))
    if not files:
        return None, None
    latest = files[-1]
    with open(latest, "r", encoding="utf-8") as f:
        return os.path.basename(latest), json.load(f)


def build_active_week_from_plan(plan_filename: str, plan: dict) -> dict:
    sessions_by_day: dict[str, list[dict]] = {}
    day_order = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    for item in plan.get("sessions", []):
        d = item.get("day", "Mon")
        sessions_by_day.setdefault(d, []).append(item)

    # Match gym card dynamically from session purpose (handles shifted days like Tue Gym 1 in W53)
    def resolve_gym_card(day_items: list[dict]) -> str | None:
        for s in day_items:
            if s.get("discipline") == "strength":
                p = s.get("purpose", "").lower()
                if "gym 1" in p:
                    return "gym1"
                if "gym 2" in p:
                    return "gym2"
                if "gym 3" in p:
                    return "gym3"
        return None

    days_out = []
    for d in day_order:
        items = sessions_by_day.get(d, [])
        if not items:
            days_out.append(
                {
                    "day": d,
                    "date": plan.get("week", "").split("_")[0],
                    "title": "Rest",
                    "status": "Rest",
                    "kind": "rest",
                    "sessions": [
                        {
                            "type": "Rest",
                            "dur": "0 min",
                            "zone": "Recovery",
                            "detail": "Scheduled off-day recovery.",
                        }
                    ],
                }
            )
            continue

        disciplines = [s.get("discipline", "rest") for s in items]
        if all(x == "rest" for x in disciplines):
            kind = "rest"
            status = "Rest"
        elif "run" in disciplines and len(items) == 1:
            kind = "run"
            status = "Run"
        elif len(items) >= 2:
            kind = "double"
            status = "Double"
        elif "strength" in disciplines:
            kind = "gym"
            status = "Gym"
        else:
            kind = "bike"
            status = "Z2 Flush"

        formatted_sessions = []
        for s in items:
            dur = s.get("duration_min", 0)
            formatted_sessions.append(
                {
                    "type": str(s.get("discipline", "session")).title(),
                    "dur": f"{dur} min" if dur else "0 min",
                    "zone": s.get("target_zone") or "Recovery",
                    "detail": s.get("notes") or s.get("purpose") or "",
                }
            )

        lead_title = " + ".join(s.get("purpose", "").split(":")[0] for s in items)
        if len(lead_title) > 54:
            lead_title = items[0].get("purpose", d)

        entry = {
            "day": d,
            "date": plan.get("week", "").split("_")[0],
            "title": lead_title,
            "status": status,
            "kind": kind,
            "sessions": formatted_sessions,
        }
        gym_card_id = resolve_gym_card(items)
        if gym_card_id:
            entry["gymCard"] = gym_card_id
        days_out.append(entry)

    wt = plan.get("weekly_targets", {})
    return {
        "id": "active",
        "planFile": plan_filename,
        "weekCode": plan.get("week", "Active"),
        "label": f"{plan.get('week', 'Active').split('_')[0]} · Active Plan",
        "headline": plan.get("phase", "Active weekly block"),
        "isRecoveryWeek": False,
        "targets": {
            "runKm": f"{wt.get('run_km', 0)} km",
            "bikeMin": f"{wt.get('bike_min', 0)} min",
            "swim": "0 (Winter)" if wt.get("swim_sessions", 0) == 0 else f"{wt.get('swim_sessions')} sess",
            "gym": f"{wt.get('strength_sessions', 0)}x lifts",
        },
        "days": days_out,
    }


def main() -> None:
    with open(ATHLETE_PATH, "r", encoding="utf-8") as f:
        athlete = json.load(f)

    plan_file, active_plan = find_latest_plan()
    vo2_hist = [
        {
            "date": row["date"],
            "value": row["value"],
            "km": row.get("distance_km", 0),
        }
        for row in athlete.get("vo2max_history", [])
    ]
    lthr_hist = [
        {
            "date": row["date"],
            "bpm": row.get("lthr_bpm", row.get("value")),
            "pace": row.get("threshold_pace", row.get("pace")),
        }
        for row in athlete.get("lthr_history", [])
    ]

    active_week = (
        build_active_week_from_plan(plan_file, active_plan)
        if active_plan and plan_file
        else None
    )

    dataset = {
        "syncedAsOf": "2026-12-31",
        "athlete": {
            "name": "Dhaval",
            "age": 22,
            "heightCm": athlete.get("height_cm", 183),
            "weightKgLastSynced": athlete.get("weight_kg", 92.8),
            "weightDate": athlete.get("weight_updated", "2026-12-15"),
            "targetWeightKg": 85.0,
            "runsOnWatch": athlete.get("runs_completed_on_watch", 38),
            "longestRunKm": athlete.get("longest_run_km", 21.3),
            "longestBikeKm": 34.33,
            "vo2max": athlete.get("vo2max", 59),
            "vo2maxUpdated": athlete.get("vo2max_updated", "2026-12-27"),
            "lthrLiveBpm": athlete.get("lthr", 188),
            "lthrLivePace": sec_to_pace(athlete.get("threshold_pace_sec_per_km", 374)),
            "lthrUpdated": athlete.get("lthr_updated", "2026-12-27"),
            "hmProvisionalLthrBpm": 190,
            "maxHrObserved": athlete.get("hr_max_observed", 200),
            "proteinFloorG": athlete.get("protein_floor_g", 150),
            "latestSleep": {
                "date": "2026-12-30",
                "durationLabel": "7h 48m",
                "window": "00:55 -> 08:44",
                "score": 82,
                "rhrBpm": 59,
            },
        },
        "vo2maxHistory": vo2_hist,
        "lthrHistory": lthr_hist,
        "puneHm": {
            "date": "2026-12-13",
            "trackId": "1797116796",
            "officialChip": "2:13:59",
            "watchHalfSplit": "2:12:38",
            "watchDistanceKm": 21.30,
            "watchTime": "2:14:05",
            "tenKmPb": "57:50",
            "avgHr": 186,
            "maxHr": 197,
            "zone6Pct": 90.5,
            "exerciseLoad": 845,
            "walkBreakSecTotal": 748,
            "weather": "18.1-19.5 C, RH 70-78%",
            "kmSplits": [
                {"km": 1, "paceSec": 336, "hr": 179, "cad": 160},
                {"km": 2, "paceSec": 338, "hr": 189, "cad": 159},
                {"km": 3, "paceSec": 345, "hr": 184, "cad": 160},
                {"km": 4, "paceSec": 347, "hr": 185, "cad": 158},
                {"km": 5, "paceSec": 353, "hr": 187, "cad": 159},
                {"km": 6, "paceSec": 342, "hr": 191, "cad": 159},
                {"km": 7, "paceSec": 340, "hr": 193, "cad": 161},
                {"km": 8, "paceSec": 351, "hr": 193, "cad": 158},
                {"km": 9, "paceSec": 363, "hr": 192, "cad": 156},
                {"km": 10, "paceSec": 358, "hr": 191, "cad": 157},
                {"km": 11, "paceSec": 366, "hr": 189, "cad": 159},
                {"km": 12, "paceSec": 383, "hr": 189, "cad": 155},
                {"km": 13, "paceSec": 401, "hr": 190, "cad": 151},
                {"km": 14, "paceSec": 365, "hr": 191, "cad": 156},
                {"km": 15, "paceSec": 415, "hr": 186, "cad": 148, "note": "Left calf cramp"},
                {"km": 16, "paceSec": 423, "hr": 190, "cad": 148},
                {"km": 17, "paceSec": 413, "hr": 188, "cad": 150},
                {"km": 18, "paceSec": 397, "hr": 189, "cad": 152},
                {"km": 19, "paceSec": 405, "hr": 185, "cad": 149, "note": "Bilateral calf + ham cramps"},
                {"km": 20, "paceSec": 417, "hr": 177, "cad": 146},
                {"km": 21, "paceSec": 449, "hr": 175, "cad": 139},
            ],
        },
        "weeks": {
            **( {"active": active_week} if active_week else {} ),
            "q1Template": {
                "id": "q1Template",
                "weekCode": "Q1 · Path A",
                "label": "Q1 Base · Dec 21+ (10h)",
                "headline": "Path A Cut-First: 10 hrs/wk (4 runs 22-30 km, 3 gym days, Montra Z2 -> Jan swim).",
                "isRecoveryWeek": False,
                "targets": {"runKm": "22-30 km", "bikeMin": "145-210m", "swim": "2x45m (Jan)", "gym": "3x55m"},
                "days": [
                    {
                        "day": "Mon",
                        "date": "Double",
                        "title": "AM Swim/Bike + PM Gym 1 (Upper)",
                        "status": "~1h 35m",
                        "kind": "double",
                        "gymCard": "gym1",
                        "sessions": [
                            {"type": "Swim / Bike", "dur": "40-45 min", "zone": "Z2", "detail": "Jan+: Swim #1 continuous build. Dec (W52-W53): 40m Z2 stationary bike / Montra / rower."},
                            {"type": "Gym", "dur": "55 min", "zone": "2 RIR", "detail": "Gym 1: Incline DB Press, Chest-Supp Row, Fly, EZ/Cable Curl, Pushdowns, Cable Crunches."},
                        ],
                    },
                    {
                        "day": "Tue",
                        "date": "Single",
                        "title": "Quality Run #1 + ATFL Prehab",
                        "status": "~50 min",
                        "kind": "run",
                        "sessions": [
                            {"type": "Run", "dur": "45-50 min", "zone": "Speed", "detail": "W53 strides (6x20s) -> W55+ alt 6x2m @ 5:00/km (10K) & 4-5x1k / 3x2k @ 5:20-5:35/km (LT). Carbs pre/post."},
                            {"type": "Prehab", "dur": "10 min", "zone": "Ankle", "detail": "Single-leg balance + banded ankle inversion/eversion."},
                        ],
                    },
                    {
                        "day": "Wed",
                        "date": "Double",
                        "title": "AM Easy Run + PM Gym 2 (Cramp Armor)",
                        "status": "~1h 35m",
                        "kind": "double",
                        "gymCard": "gym2",
                        "sessions": [
                            {"type": "Run", "dur": "35-40 min", "zone": "<155 bpm", "detail": "5-6 km aerobic pace (155+ spm). Zero chasing pace."},
                            {"type": "Gym", "dur": "55 min", "zone": "2-3 RIR", "detail": "Gym 2 Lower Cramp Armor: Leg Press, 3s-ecc Leg Curl, DB RDL, Split Squat, Straight + Seated Calves, Ab Wheel."},
                        ],
                    },
                    {
                        "day": "Thu",
                        "date": "Rest",
                        "title": "Rest Firewall",
                        "status": "0 min",
                        "kind": "rest",
                        "sessions": [
                            {"type": "Rest", "dur": "0 min", "zone": "Reset", "detail": "10k steps max + mobility. Keeps cortisol down and Friday biceps/back explosive."},
                        ],
                    },
                    {
                        "day": "Fri",
                        "date": "Double",
                        "title": "AM Swim/Bike + PM Gym 3 (Back/Biceps)",
                        "status": "~1h 40m",
                        "kind": "double",
                        "gymCard": "gym3",
                        "sessions": [
                            {"type": "Swim / Bike", "dur": "45 min", "zone": "Z2", "detail": "Jan+: Swim #2 (45m). Dec (W52-W53): 45m Z2 Montra or stationary bike."},
                            {"type": "Gym", "dur": "55 min", "zone": "1-2 RIR", "detail": "Gym 3: Neutral Pulldown, Cable Row, Laterals, Face Pulls, 45d Incline Curls, Hammer Curls, Hanging Leg Raises."},
                        ],
                    },
                    {
                        "day": "Sat",
                        "date": "Easy",
                        "title": "Easy Run #3 + Crisp Strides (No Double)",
                        "status": "~30 min",
                        "kind": "run",
                        "sessions": [
                            {"type": "Run", "dur": "30 min", "zone": "Easy+Strides", "detail": "Keep Saturday strictly light (never bike+run double on Sat) + 4x15s crisp strides @ 165+ spm."},
                        ],
                    },
                    {
                        "day": "Sun",
                        "date": "Anchor",
                        "title": "Long Bike + Long Run Brick or Long Endurance",
                        "status": "90-150m",
                        "kind": "double",
                        "sessions": [
                            {"type": "Bike", "dur": "60-150 min", "zone": "Z2 (<145 bpm)", "detail": "Long Montra Z2 ride (45-75m pre-run brick OR 60-75 km standalone cycling week)."},
                            {"type": "Run", "dur": "45-100 min", "zone": "Z2 + Finish", "detail": "10-14 km Long Run (last 2-3 km @ 5:40-6:05/km steady W55+). Practice 1 gel + Electral >=70m."},
                        ],
                    },
                ],
            },
        },
        "gymCards": {
            "shoulderPrep": [
                {"id": "sp1", "name": "Band Pull-Aparts", "spec": "2 x 15 reps", "cue": "Shoulder blades back and down"},
                {"id": "sp2", "name": "External Rotations", "spec": "2 x 12 / side", "cue": "Elbow pinned to rib"},
                {"id": "sp3", "name": "Scapular Wall Slides", "spec": "2 x 10 reps", "cue": "Ribs down, smooth slide overhead"},
            ],
            "cards": {
                "gym1": {
                    "id": "gym1",
                    "label": "Gym 1 (Mon) · Upper",
                    "subtitle": "55 min · W52+ · Upper Push/Pull + Biceps #1 + Core",
                    "requireShoulderPrep": True,
                    "exercises": [
                        {"id": "g1_1", "name": "30d Incline DB Press (Neutral Wks 1-2)", "sets": 3, "reps": "8-10", "restSec": 90, "note": "2s lower, strong press (2 RIR)"},
                        {"id": "g1_2", "name": "Chest-Supported / T-Bar Row", "sets": 3, "reps": "8-10", "restSec": 90, "note": "Drive elbows cleanly back (2 RIR)"},
                        {"id": "g1_3", "name": "Flat Machine Press or Pec Deck Fly", "sets": 3, "reps": "10-12", "restSec": 75, "note": "1-2 RIR; optional dips W54+"},
                        {"id": "g1_4", "name": "EZ-Bar or Cable Bicep Curls", "sets": 4, "reps": "8-10", "restSec": 75, "note": "Elbows pinned, zero body swing (1-2 RIR)"},
                        {"id": "g1_5", "name": "Rope Tricep Pushdowns", "sets": 3, "reps": "10-12", "restSec": 60, "note": "Balanced arm fullness (1-2 RIR)"},
                        {"id": "g1_6", "name": "Heavy Kneeling Cable Crunches", "sets": 3, "reps": "12-15", "restSec": 60, "note": "Add weight weekly, curl ribs to pelvis"},
                    ],
                },
                "gym2": {
                    "id": "gym2",
                    "label": "Gym 2 (Wed) · Trail Armor",
                    "subtitle": "55 min · Ankle + Quad + Hamstring + Calf Armor · W52-53: 2 sets @ 3 RIR",
                    "requireShoulderPrep": False,
                    "exercises": [
                        {"id": "g2_1", "name": "Leg Press (Shoulder-Width)", "sets": 3, "reps": "8-10", "restSec": 120, "note": "Quad climb & braking power (2-3 RIR, never failure)"},
                        {"id": "g2_2", "name": "Lying / Seated Leg Curl (3s lower)", "sets": 3, "reps": "10-12", "restSec": 75, "note": "#1 hamstring armor vs Km 19 cramps & steep hills"},
                        {"id": "g2_3", "name": "Dumbbell Romanian Deadlift (RDL)", "sets": 3, "reps": "8-10", "restSec": 90, "note": "Posterior-chain eccentric durability, flat back"},
                        {"id": "g2_4", "name": "Bulgarian Split Squat / 3s Step-Downs", "sets": 3, "reps": "8 / leg", "restSec": 75, "note": "Downhill quad braking + single-leg trail stability"},
                        {"id": "g2_5", "name": "Standing Straight-Knee Calf Raises", "sets": 3, "reps": "12-15", "restSec": 60, "note": "2s pause at full bottom stretch"},
                        {"id": "g2_6", "name": "Seated Bent-Knee Calf Raises", "sets": 3, "reps": "15", "restSec": 60, "note": "Soleus uphill & distance-running armor"},
                        {"id": "g2_7", "name": "Banded Ankle Inv/Ev + Clock Balance", "sets": 2, "reps": "15/way + 25s", "restSec": 45, "note": "Direct ATFL & non-trail-shoe ankle stability + tibialis"},
                        {"id": "g2_8", "name": "Pallof Press + Ab Wheel Rollouts", "sets": 3, "reps": "10/side + 8-12", "restSec": 60, "note": "Off-camber trail torso stability + waist control"},
                    ],
                },
                "gym3": {
                    "id": "gym3",
                    "label": "Gym 3 (Fri) · Back/Arms",
                    "subtitle": "55 min · Back Width, Delts, Biceps #2 + Lower Abs",
                    "requireShoulderPrep": True,
                    "exercises": [
                        {"id": "g3_1", "name": "Neutral-Grip Lat Pulldown", "sets": 3, "reps": "8-10", "restSec": 90, "note": "V-taper lats without shoulder pinch (2 RIR)"},
                        {"id": "g3_2", "name": "Seated Cable Row (45d Elbows)", "sets": 3, "reps": "10-12", "restSec": 75, "note": "Mid-back thickness (2 RIR)"},
                        {"id": "g3_3", "name": "DB Lateral Raises (2s Eccentric)", "sets": 4, "reps": "12-15", "restSec": 60, "note": "Side-delt silhouette (1-2 RIR)"},
                        {"id": "g3_4", "name": "Rope Face Pulls", "sets": 3, "reps": "15", "restSec": 60, "note": "External rotate at forehead"},
                        {"id": "g3_5", "name": "45d Incline DB Curls (Deep Stretch)", "sets": 4, "reps": "8-12", "restSec": 75, "note": "Long-head bicep peak (1-2 RIR)"},
                        {"id": "g3_6", "name": "Cross-Body / Rope Hammer Curls", "sets": 4, "reps": "10-12", "restSec": 60, "note": "12 total direct bicep sets/wk with Mon"},
                        {"id": "g3_7", "name": "Hanging / Chair Leg Raises", "sets": 3, "reps": "10-15", "restSec": 60, "note": "Slow negative, zero swinging"},
                    ],
                },
            },
        },
        "nutrition": {
            "creatineExcluded": True,
            "dayProfiles": [
                {"id": "double", "label": "Double / Gym", "kcal": "2,050-2,200", "proteinFloor": 155, "carbs": "200-230g", "fat": "55-65g", "note": "Mon, Wed, Fri, Sat: Path A cut active (~0.6-0.7 kg/wk)."},
                {"id": "fuel", "label": "Tue / Sun Anchor", "kcal": "2,200-2,350", "proteinFloor": 155, "carbs": "240-270g", "fat": "55-65g", "note": "Fuel quality Tue run & Sun >=70m run/ride with Electral + gel."},
                {"id": "rest", "label": "Thu Rest", "kcal": "1,750-1,900", "proteinFloor": 155, "carbs": "120-145g", "fat": "60-70g", "note": "Lower starchy carbs cleanly while holding protein steady."},
            ],
            "proteinAnchors": [
                {"id": "pa1", "meal": "Morning / Post-AM", "item": "1 scoop Whey + 45g oats + 250 ml milk/curd + banana (or 2 paneer besan chillas)", "proteinG": 42},
                {"id": "pa2", "meal": "Gujarati Home Lunch", "item": "2 rotis/rice + dal/kathol + sabji (<=1 tsp oil) + 100g low-fat paneer or 40g soya + chaas", "proteinG": 38},
                {"id": "pa3", "meal": "Post-PM Gym", "item": "1 scoop Whey Protein in cold water immediately post-lift", "proteinG": 27},
                {"id": "pa4", "meal": "Dinner by 20:30 (Low Salt)", "item": "150-180g grilled paneer/tofu + veg + soup OR 50g soya bhurji + 200g curd raita", "proteinG": 48},
            ],
            "rules": [
                "Last bite by 20:30-21:00 (>=2.5h pre-sleep) to clear morning face & waist bloat.",
                "Drink 3.5-4.0 L water/day; avoid pickles, papad, namkeen & extra table salt at night.",
                "Zero creatine (excluded per Dhaval 2026-12-08).",
                "Practice Electral + gel on every weekend session >=70 min.",
            ],
        },
        "tripwires": [
            {"name": "Stress + Fatigue", "status": "RHR 59 · 403 Load", "pill": "neg", "detail": "2-3d life stress + 403 Load -> Thu ride +18 bpm (150 vs 132). Fri AM bike SCRATCHED; dial Thu Gym 2 (or skip); gate Sun 8-9k if RHR >=59."},
            {"name": "Jawai 25K (31 Jan)", "status": "SUB-2:30 LOCKED", "pill": "pos", "detail": "W53: 28 km + Sun 11.5k 1L vest shakedown. Wear firmer NB shoes + cold-air buff (9-10C AM)."},
            {"name": "Calves & Left ATFL", "status": "100% Fit (Brick PR)", "pill": "pos", "detail": "Cleared 34.33k bike + 8.38k run (5:27/4:44 finish) w/ zero cramps/pain; keep Wed Gym 2 armor."},
            {"name": "Right Shoulder & Swim", "status": "~90% · Mild Strain", "pill": "warn", "detail": "29 Dec stone-throw tweak (OPEN). 5m warmup, skip Ab Wheel/dead-hang/45d curls if tug; 2-3 RIR. Swim deferred in winter."},
        ],
        "milestones": [
            {"phase": "W52-W57 (21 Dec-31 Jan)", "location": "Rajkot -> Jawai", "target": "W52 63.8/100 (34.3k PR) -> W53 28k (11.5k vest) -> W55 18k sim -> JAWAI 25K (<2:30 A / <2:40 floor)"},
            {"phase": "W58-Q1 (1 Feb-Mid Mar)", "location": "Rajkot", "target": "Post-Jawai flush -> Speed Block (5:00/km 10K & 5:25/km LT + 5K TT) + Path A -5-6 kg (no winter swim)"},
            {"phase": "Q2 (Apr-Jun 2027)", "location": "Germany", "target": "Reach ~82-83 kg · Road/Tri Bike (100 km ride, 28-30 km/h) · 30->40 km/wk · Sub-2:00 HM"},
            {"phase": "Q3 (Jul-Sep 2027)", "location": "Germany", "target": "Sub-50:00 10K · Olympic Distance Tri (1.5k / 40k / 10k) · 70-90 km steady bike"},
            {"phase": "Q4 (Oct-Dec 2027)", "location": "Germany", "target": "90 km Bike <3:00 (>=30 km/h / ~240-260W) · Optional Sub-4:00 FM only if green @ maintenance"},
            {"phase": "2028 Flagship", "location": "Race Day", "target": "Sub-6:00 IRONMAN 70.3 (~44m swim + ~2:55 bike + ~2:08 run + 9m T1/T2)"},
        ],
    }

    assert sum(p["proteinG"] for p in dataset["nutrition"]["proteinAnchors"]) == 155
    assert len(dataset["puneHm"]["kmSplits"]) == 21
    assert len(dataset["vo2maxHistory"]) >= 1

    header = (
        "// Auto-generated by scripts/sync_mobile_data.py from config/athlete.json & active plans/*.json.\n"
        "// Strictly read-only presentation dataset.\n"
    )
    js_body = f"window.COACH_DATA = {json.dumps(dataset, indent=2)};\n"
    OUT_PATH.write_text(header + js_body, encoding="utf-8")

    # Bust browser/GitHub Pages 10-min cache cleanly on styles.css, data.js & app.js
    if INDEX_PATH.exists():
        html = INDEX_PATH.read_text(encoding="utf-8")
        for asset in ("styles.css", "data.js", "app.js"):
            asset_path = ROOT / "mobile" / asset
            if asset_path.exists():
                digest = hashlib.sha256(asset_path.read_bytes()).hexdigest()[:8]
                html = re.sub(
                    rf'({re.escape(asset)})(\?v=[a-zA-Z0-9_-]+)?',
                    rf'\g<1>?v={digest}',
                    html,
                )
        INDEX_PATH.write_text(html, encoding="utf-8")

    print(f"Synced {OUT_PATH} | vo2max={dataset['athlete']['vo2max']} ({len(vo2_hist)} pts) | active={plan_file}")


if __name__ == "__main__":
    main()
