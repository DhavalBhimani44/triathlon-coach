(function () {
  const D = window.COACH_DATA;
  const weekdayMap = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  const currentDay = weekdayMap[new Date().getDay()] || "Mon";
  const defaultWeekId = D.weeks.active ? "active" : "q1Template";

  const isRecovery = Boolean(D.weeks.active && D.weeks.active.isRecoveryWeek);

  const view = {
    tab: "today",
    weekId: defaultWeekId,
    day: currentDay,
    gymCardId: isRecovery ? "w51Upper1" : "gym1",
    fuelProfileId: isRecovery ? "w51" : "double"
  };

  function esc(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function fmtPace(sec) {
    const m = Math.floor(sec / 60);
    const s = String(sec % 60).padStart(2, "0");
    return m + ":" + s;
  }

  function shortDayTag(dayObj) {
    if (dayObj.kind === "rest") return "Off";
    if (dayObj.kind === "double") return "2x";
    if (dayObj.kind === "gym") return "Lift";
    if (dayObj.kind === "bike") return "Bike";
    if (dayObj.kind === "run") return dayObj.status === "Gated" ? "Gate" : "Run";
    return "Plan";
  }

  function renderTopbar() {
    const meta = document.getElementById("topbar-meta");
    if (!meta) return;
    meta.textContent = "VO2 " + D.athlete.vo2max + " · " + D.athlete.weightKgLastSynced.toFixed(1) + " kg · " + D.syncedAsOf;
  }

  function renderToday() {
    const week = D.weeks[view.weekId] || D.weeks[defaultWeekId];
    const dayObj = week.days.find((d) => d.day === view.day) || week.days[0];

    const weekButtons = Object.values(D.weeks)
      .map(
        (w) =>
          `<button class="chip-btn" type="button" data-action="set-week" data-week="${w.id}" aria-pressed="${
            week.id === w.id
          }">${esc(w.label)}</button>`
      )
      .join("");

    const dayStrip = week.days
      .map(
        (d) => `
      <button class="day-pill" type="button" data-action="set-day" data-day="${d.day}" aria-pressed="${
          dayObj.day === d.day
        }" aria-label="${esc(d.day)} ${esc(d.title)}">
        <span class="day-name">${d.day.slice(0, 3)}</span>
        <span class="day-bar kind-${esc(d.kind || "rest")}" aria-hidden="true"></span>
        <span class="day-tag">${esc(shortDayTag(d))}</span>
      </button>`
      )
      .join("");

    const sessionsHtml = dayObj.sessions
      .map(
        (s) => `
      <div class="row">
        <div class="row-main">
          <div class="row-title">${esc(s.type)} · <span class="num">${esc(s.dur)}</span></div>
          <div class="row-sub">${esc(s.detail)}</div>
        </div>
        <div class="row-right">
          <span class="pill pill-neutral">${esc(s.zone)}</span>
        </div>
      </div>`
      )
      .join("");

    const gateBanner = week.isRecoveryWeek
      ? `
      <section class="notice-card" aria-label="W51 recovery gate">
        <p class="notice-title">W51 Run Re-Entry Gate (Pre-Sat/Sun)</p>
        <p class="notice-body">Zero running Mon-Fri. Jog 3.5-4.0 km on Sat/Sun strictly after walking down stairs 0/10 pain-free AND passing 10x single-leg calf raises per side.</p>
      </section>`
      : "";

    const gymJump = dayObj.gymCard
      ? `<div style="margin-top:12px;"><button class="btn-primary" type="button" data-action="open-gym-card" data-card="${esc(
          dayObj.gymCard
        )}">View Gym Exercise Card</button></div>`
      : "";

    return `
      <div class="screen-head">
        <div>
          <h1 class="screen-title">${esc(dayObj.day)} · ${esc(week.weekCode)}</h1>
          <p class="finding">${esc(week.headline)}</p>
        </div>
      </div>

      <div class="chip-row" role="group" aria-label="Select schedule view">
        ${weekButtons}
      </div>

      <div class="week-strip" role="group" aria-label="Days of week">
        ${dayStrip}
      </div>

      <section class="card" aria-labelledby="today-session-heading">
        <div class="card-head">
          <h2 class="card-title" id="today-session-heading">${esc(dayObj.title)}</h2>
          <span class="pill ${dayObj.status === "Rest" ? "pill-neutral" : "pill-pos"}">${esc(dayObj.status)}</span>
        </div>
        <div class="list">${sessionsHtml}</div>
        ${gymJump}
      </section>

      ${gateBanner}

      <section class="kpi-strip" aria-label="Weekly targets and readiness">
        <div class="kpi-cell">
          <span class="kpi-label">Run Target</span>
          <span class="kpi-value num">${esc(week.targets.runKm)}</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Bike / Erg</span>
          <span class="kpi-value num">${esc(week.targets.bikeMin)}</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Gym / Swim</span>
          <span class="kpi-value num">${esc(week.targets.gym)}</span>
          <span class="kpi-sub">Pool opens Jan (${esc(week.targets.swim)})</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Last RHR · VO2max</span>
          <span class="kpi-value num">${D.athlete.latestSleep.rhrBpm} <span class="kpi-unit">bpm</span></span>
          <span class="kpi-sub">VO2max ${D.athlete.vo2max} · Watch #${D.athlete.runsOnWatch}</span>
        </div>
      </section>
    `;
  }

  function renderGym() {
    const cards = D.gymCards.cards;
    const card = cards[view.gymCardId] || cards.w51Upper1;
    const totalSets = card.exercises.reduce((sum, ex) => sum + ex.sets, 0);

    const cardChips = Object.values(cards)
      .map(
        (c) =>
          `<button class="chip-btn" type="button" data-action="set-gym-card" data-card="${c.id}" aria-pressed="${
            card.id === c.id
          }">${esc(c.label)}</button>`
      )
      .join("");

    const prepBlock = card.requireShoulderPrep
      ? `
      <section class="card" aria-labelledby="prep-heading">
        <div class="card-head">
          <h2 class="card-title" id="prep-heading">Mandatory 5-Min Shoulder Prep</h2>
          <span class="pill pill-warn">Right 95%</span>
        </div>
        <div class="prep-strip">
          ${D.gymCards.shoulderPrep
            .map(
              (sp) => `
            <div class="prep-cell">
              <div class="prep-name">${esc(sp.name)}</div>
              <div class="prep-spec num">${esc(sp.spec)}</div>
            </div>`
            )
            .join("")}
        </div>
      </section>`
      : "";

    const liftRows = card.exercises
      .map(
        (ex) => `
      <div class="row">
        <div class="row-main">
          <div class="row-title">${esc(ex.name)}</div>
          <div class="row-sub">${esc(ex.note)}</div>
        </div>
        <div class="row-right">
          <div class="lift-sets num">${ex.sets} x ${esc(ex.reps)}</div>
          <div class="lift-rest num">Rest ${ex.restSec}s</div>
        </div>
      </div>`
      )
      .join("");

    return `
      <div class="screen-head">
        <div>
          <h1 class="screen-title">Gym Blueprints</h1>
          <p class="finding">${esc(card.subtitle)}</p>
        </div>
      </div>

      <div class="chip-row" role="group" aria-label="Select workout template">
        ${cardChips}
      </div>

      <section class="kpi-strip-3" aria-label="Workout volume summary">
        <div class="kpi-cell">
          <span class="kpi-label">Exercises</span>
          <span class="kpi-value num">${card.exercises.length}</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Working Sets</span>
          <span class="kpi-value num">${totalSets}</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Target Tempo</span>
          <span class="kpi-value num" style="font-size:16px; line-height:1.5;">2-3 RIR</span>
        </div>
      </section>

      ${prepBlock}

      <section class="card" aria-labelledby="lift-heading">
        <div class="card-head">
          <h2 class="card-title" id="lift-heading">${esc(card.label)}</h2>
          <span class="meta">Double progression +1.25-2.5 kg</span>
        </div>
        <div class="list">${liftRows}</div>
      </section>
    `;
  }

  function renderFuel() {
    const prof =
      D.nutrition.dayProfiles.find((p) => p.id === view.fuelProfileId) || D.nutrition.dayProfiles[0];

    const profButtons = D.nutrition.dayProfiles
      .map(
        (p) =>
          `<button class="chip-btn" type="button" data-action="set-fuel" data-fuel="${p.id}" aria-pressed="${
            prof.id === p.id
          }">${esc(p.label)}</button>`
      )
      .join("");

    const anchors = D.nutrition.proteinAnchors;
    const totalProtein = anchors.reduce((a, b) => a + b.proteinG, 0);

    const stackBarHtml = anchors
      .map((a, idx) => {
        const pct = ((a.proteinG / totalProtein) * 100).toFixed(1);
        return `<div class="stack-seg-${idx}" style="width:${pct}%" title="${esc(a.meal)}: ${a.proteinG}g"></div>`;
      })
      .join("");

    const anchorRows = anchors
      .map(
        (a) => `
      <div class="row">
        <div class="row-main">
          <div class="row-title">${esc(a.meal)}</div>
          <div class="row-sub">${esc(a.item)}</div>
        </div>
        <div class="row-right num"><strong>${a.proteinG} g</strong></div>
      </div>`
      )
      .join("");

    return `
      <div class="screen-head">
        <div>
          <h1 class="screen-title">Path A Nutrition</h1>
          <p class="finding">${esc(prof.note)}</p>
        </div>
      </div>

      <div class="chip-row" role="group" aria-label="Select calorie day type">
        ${profButtons}
      </div>

      <section class="kpi-strip" aria-label="Daily macro targets">
        <div class="kpi-cell">
          <span class="kpi-label">Calories Target</span>
          <span class="kpi-value num">${esc(prof.kcal)}</span>
          <span class="kpi-sub">kcal / day</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Protein Floor</span>
          <span class="kpi-value num">${totalProtein}<span class="kpi-unit">g / day</span></span>
          <span class="kpi-sub">150-165 g target</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Carbs (Timed AM/Lunch)</span>
          <span class="kpi-value num">${esc(prof.carbs)}</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Fats Target</span>
          <span class="kpi-value num">${esc(prof.fat)}</span>
        </div>
      </section>

      <section class="card" aria-labelledby="anchors-heading">
        <div class="card-head">
          <h2 class="card-title" id="anchors-heading">4 Pure-Veg Protein Anchors (${totalProtein} g)</h2>
          <span class="pill pill-neutral">Zero creatine</span>
        </div>
        <div class="stack-bar" aria-hidden="true">${stackBarHtml}</div>
        <div class="chart-legend">
          <span><span class="legend-dot stack-seg-0"></span>AM 42g</span>
          <span><span class="legend-dot stack-seg-1"></span>Lunch 38g</span>
          <span><span class="legend-dot stack-seg-2"></span>Post 27g</span>
          <span><span class="legend-dot stack-seg-3"></span>Dinner 48g</span>
        </div>
        <div class="list">${anchorRows}</div>
      </section>

      <section class="card" aria-labelledby="hygiene-heading">
        <div class="card-head">
          <h2 class="card-title" id="hygiene-heading">Anti-Bloat & Weighing Rules</h2>
          <span class="meta">Weigh-in: Tue 15 Dec AM</span>
        </div>
        <div class="list">
          ${D.nutrition.rules.map((r) => `<div class="row"><div class="row-sub" style="color:var(--text);">${esc(r)}</div></div>`).join("")}
        </div>
      </section>
    `;
  }

  function renderVo2ChartSvg() {
    const pts = D.vo2maxHistory || [];
    if (!pts.length) return "<p class='meta'>No VO2max history synced yet.</p>";
    const W = 360;
    const H = 150;
    const padL = 34;
    const padR = 18;
    const padT = 16;
    const padB = 24;
    const plotW = W - padL - padR;
    const plotH = H - padT - padB;

    const vals = pts.map((p) => p.value);
    const vMin = Math.min(48, Math.min(...vals) - 1);
    const vMax = Math.max(60, Math.max(...vals) + 1);
    const xOf = (i) => padL + (pts.length === 1 ? plotW / 2 : (i / (pts.length - 1)) * plotW);
    const yOf = (v) => padT + ((vMax - v) / (vMax - vMin)) * plotH;

    const gridVals = [48, 52, 56, 60].filter((v) => v >= vMin && v <= vMax);
    const gridSvg = gridVals
      .map((v) => {
        const y = yOf(v).toFixed(1);
        return `
          <line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" stroke="#e5e5e5" stroke-dasharray="2 2"/>
          <text x="${padL - 6}" y="${Number(y) + 4}" text-anchor="end" font-size="11" fill="#52565c">${v}</text>`;
      })
      .join("");

    const linePts = pts.map((p, i) => `${xOf(i).toFixed(1)},${yOf(p.value).toFixed(1)}`).join(" ");
    const first = pts[0];
    const last = pts[pts.length - 1];
    const lastX = xOf(pts.length - 1).toFixed(1);
    const lastY = yOf(last.value).toFixed(1);

    return `
      <svg viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="VO2max trajectory from ${first.value} to ${last.value} across ${pts.length} runs">
        ${gridSvg}
        <polyline fill="none" stroke="#1d5fbf" stroke-width="2.2" points="${linePts}"/>
        <circle cx="${lastX}" cy="${lastY}" r="4" fill="#1d5fbf"/>
        <text x="${padL}" y="${H - 6}" text-anchor="start" font-size="11" fill="#52565c">${esc(first.date.slice(5))} (${first.value})</text>
        <text x="${W - padR}" y="${H - 6}" text-anchor="end" font-size="11" fill="#0a0a0a" font-weight="600">${esc(last.date.slice(5))} (${last.value})</text>
      </svg>`;
  }

  function renderHmChartSvg() {
    const splits = D.puneHm.kmSplits;
    const W = 360;
    const H = 172;
    const padL = 42;
    const padR = 14;
    const padT = 14;
    const padB = 26;
    const plotW = W - padL - padR;
    const plotH = H - padT - padB;

    const pMin = 300;
    const pMax = 480;
    const xOf = (i) => padL + (i / (splits.length - 1)) * plotW;
    const yPace = (sec) => padT + ((sec - pMin) / (pMax - pMin)) * plotH;

    const hMin = 165;
    const hMax = 200;
    const yHr = (hr) => padT + ((hMax - hr) / (hMax - hMin)) * plotH;

    const gridPaces = [300, 360, 420, 480];
    const gridSvg = gridPaces
      .map((sec) => {
        const y = yPace(sec).toFixed(1);
        return `
          <line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" stroke="#e5e5e5" stroke-dasharray="2 2"/>
          <text x="${padL - 6}" y="${Number(y) + 4}" text-anchor="end" font-size="11" fill="#52565c">${fmtPace(sec)}</text>`;
      })
      .join("");

    const pacePts = splits.map((s, i) => `${xOf(i).toFixed(1)},${yPace(s.paceSec).toFixed(1)}`).join(" ");
    const hrPts = splits.map((s, i) => `${xOf(i).toFixed(1)},${yHr(s.hr).toFixed(1)}`).join(" ");

    const cramp15X = xOf(14).toFixed(1);
    const cramp19X = xOf(18).toFixed(1);

    const xTicks = [0, 6, 14, 18, 20]
      .map(
        (idx) =>
          `<text x="${xOf(idx).toFixed(1)}" y="${H - 6}" text-anchor="middle" font-size="11" fill="#52565c">K${
            splits[idx].km
          }</text>`
      )
      .join("");

    return `
      <svg viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="Pune Half Marathon pace and heart rate chart">
        ${gridSvg}
        <line x1="${cramp15X}" y1="${padT}" x2="${cramp15X}" y2="${H - padB}" stroke="#c4242a" stroke-width="1" stroke-dasharray="3 2"/>
        <line x1="${cramp19X}" y1="${padT}" x2="${cramp19X}" y2="${H - padB}" stroke="#c4242a" stroke-width="1" stroke-dasharray="3 2"/>
        <polyline fill="none" stroke="#8a8a8a" stroke-width="1.5" points="${hrPts}"/>
        <polyline fill="none" stroke="#1d5fbf" stroke-width="2.2" points="${pacePts}"/>
        <circle cx="${cramp15X}" cy="${yPace(splits[14].paceSec).toFixed(1)}" r="3.5" fill="#c4242a"/>
        <circle cx="${cramp19X}" cy="${yPace(splits[18].paceSec).toFixed(1)}" r="3.5" fill="#c4242a"/>
        ${xTicks}
      </svg>`;
  }

  function renderPlan() {
    const hm = D.puneHm;
    const a = D.athlete;
    const vo2Delta = D.vo2maxHistory.length ? a.vo2max - D.vo2maxHistory[0].value : 0;

    const tripHtml = D.tripwires
      .map(
        (t) => `
      <div class="row">
        <div class="row-main">
          <div class="row-title">${esc(t.name)}</div>
          <div class="row-sub">${esc(t.detail)}</div>
        </div>
        <div class="row-right"><span class="pill pill-${t.pill}">${esc(t.status)}</span></div>
      </div>`
      )
      .join("");

    const mileHtml = D.milestones
      .map(
        (m) => `
      <div class="row">
        <div class="row-main">
          <div class="row-title">${esc(m.phase)} · <span class="meta">${esc(m.location)}</span></div>
          <div class="row-sub">${esc(m.target)}</div>
        </div>
      </div>`
      )
      .join("");

    const splitsRows = hm.kmSplits
      .map(
        (s) => `
      <tr>
        <td class="num">Km ${s.km}</td>
        <td class="num">${fmtPace(s.paceSec)}</td>
        <td class="num">${s.hr} bpm</td>
        <td class="num">${s.cad} spm</td>
      </tr>`
      )
      .join("");

    return `
      <div class="screen-head">
        <div>
          <h1 class="screen-title">Telemetry & 2028 Arc</h1>
          <p class="finding">Synced from athlete.json (${esc(D.syncedAsOf)}). VO2max updates automatically on every push.</p>
        </div>
      </div>

      <section class="kpi-strip" aria-label="Live athlete telemetry">
        <div class="kpi-cell">
          <span class="kpi-label">Watch VO2max</span>
          <span class="kpi-value num">${a.vo2max} <span class="delta-pos" style="font-size:13px; font-weight:500;">+${vo2Delta} since Aug</span></span>
          <span class="kpi-sub">Run #${a.runsOnWatch} · Longest ${a.longestRunKm} km</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Pune HM Official / Watch</span>
          <span class="kpi-value num">${hm.officialChip}</span>
          <span class="kpi-sub">21.1k PB ${hm.watchHalfSplit} · 10K ${hm.tenKmPb}</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Live LTHR / Pace</span>
          <span class="kpi-value num">${a.lthrLiveBpm} <span class="kpi-unit">bpm</span></span>
          <span class="kpi-sub">${esc(a.lthrLivePace)} · Synced ${esc(a.lthrUpdated)}</span>
        </div>
        <div class="kpi-cell">
          <span class="kpi-label">Weight -> Target</span>
          <span class="kpi-value num">${a.weightKgLastSynced.toFixed(1)}<span class="kpi-unit">-> ${a.targetWeightKg}</span></span>
          <span class="kpi-sub">Last scale ${esc(a.weightDate)} · Target -7-8 kg</span>
        </div>
      </section>

      <section class="card" aria-labelledby="vo2-chart-heading">
        <div class="card-head">
          <h2 class="card-title" id="vo2-chart-heading">VO2max Trajectory (${D.vo2maxHistory.length} Runs)</h2>
          <span class="pill pill-pos num">Current ${a.vo2max}</span>
        </div>
        <div class="chart-wrap">${renderVo2ChartSvg()}</div>
      </section>

      <section class="card" aria-labelledby="chart-heading">
        <div class="card-head">
          <h2 class="card-title" id="chart-heading">Pune HM Splits vs Heart Rate</h2>
          <span class="meta">Load ${hm.exerciseLoad} · ${hm.walkBreakSecTotal}s breaks</span>
        </div>
        <div class="chart-legend">
          <span><span class="legend-dot" style="background:#1d5fbf"></span>Pace (min/km)</span>
          <span><span class="legend-dot" style="background:#8a8a8a"></span>HR (175-193)</span>
          <span><span class="legend-dot" style="background:#c4242a"></span>Cramp Km 15, 19</span>
        </div>
        <div class="chart-wrap">${renderHmChartSvg()}</div>
        <details style="margin-top: 4px;">
          <summary class="details-toggle">View all 21 km splits</summary>
          <table class="split-table">
            <thead>
              <tr><th class="num">Km</th><th class="num">Pace</th><th class="num">Avg HR</th><th class="num">Cadence</th></tr>
            </thead>
            <tbody>${splitsRows}</tbody>
          </table>
        </details>
      </section>

      <section class="card" aria-labelledby="tripwire-heading">
        <div class="card-head">
          <h2 class="card-title" id="tripwire-heading">Active Tripwires & Injury Log</h2>
        </div>
        <div class="list">${tripHtml}</div>
      </section>

      <section class="card" aria-labelledby="ladder-heading">
        <div class="card-head">
          <h2 class="card-title" id="ladder-heading">Path A Ladder -> 2028 Sub-6:00 70.3</h2>
        </div>
        <div class="list">${mileHtml}</div>
      </section>
    `;
  }

  function render() {
    renderTopbar();
    const main = document.getElementById("main-content");
    if (!main) return;
    if (view.tab === "today") main.innerHTML = renderToday();
    else if (view.tab === "gym") main.innerHTML = renderGym();
    else if (view.tab === "fuel") main.innerHTML = renderFuel();
    else main.innerHTML = renderPlan();

    document.querySelectorAll(".nav-btn").forEach((btn) => {
      btn.setAttribute("aria-selected", String(btn.dataset.tab === view.tab));
    });
  }

  document.addEventListener("click", (e) => {
    const target = e.target.closest("[data-action]");
    if (!target) return;
    const action = target.dataset.action;

    if (action === "switch-tab") {
      view.tab = target.dataset.tab;
      render();
      window.scrollTo({ top: 0, behavior: "auto" });
    } else if (action === "set-week") {
      view.weekId = target.dataset.week;
      render();
    } else if (action === "set-day") {
      view.day = target.dataset.day;
      render();
    } else if (action === "open-gym-card") {
      view.gymCardId = target.dataset.card;
      view.tab = "gym";
      render();
      window.scrollTo({ top: 0, behavior: "auto" });
    } else if (action === "set-gym-card") {
      view.gymCardId = target.dataset.card;
      render();
    } else if (action === "set-fuel") {
      view.fuelProfileId = target.dataset.fuel;
      render();
    }
  });

  render();
})();
