"""ARA 1114 · Daily Movement Plan — pure core (no I/O).

General gradual-activity planning only: not medical advice or a prescription.
"""
from __future__ import annotations

DEMO_DATE = "2026-12-17"
DEMO_INPUT = {"currentMinutes": 10, "goalMinutes": 30, "weeks": 12,
              "daysPerWeek": 5, "intensity": "moderate"}
RATES = {"low": 0.05, "moderate": 0.10, "brisk": 0.10}


def _num(raw, name, lo, hi, default):
    try:
        v = float(raw.get(name, default))
    except (TypeError, ValueError):
        raise ValueError(f"{name} must be a number")
    if not (lo <= v <= hi):
        raise ValueError(f"{name} must be between {lo} and {hi}")
    return v


def validate(raw):
    if not isinstance(raw, dict):
        raise ValueError("input must be a JSON object")
    intensity = raw.get("intensity", "moderate")
    if intensity not in RATES:
        raise ValueError("intensity must be low, moderate or brisk")
    return {
        "currentMinutes": _num(raw, "currentMinutes", 1, 300, 10),
        "goalMinutes": _num(raw, "goalMinutes", 1, 300, 30),
        "weeks": int(_num(raw, "weeks", 1, 52, 12)),
        "daysPerWeek": int(_num(raw, "daysPerWeek", 1, 7, 5)),
        "intensity": intensity,
    }


def _sessions(cfg, weeks):
    """Session minutes per week: gradual build, easier every 4th week."""
    rate = RATES[cfg["intensity"]]
    start, goal = cfg["currentMinutes"], cfg["goalMinutes"]
    base = float(start)
    reached = start >= goal
    out = []
    for week in range(1, weeks + 1):
        easier = (cfg["intensity"] != "brisk" and week % 4 == 0
                  and week != weeks and base < goal)
        if easier:
            session = max(int(round(start)), int(round(base * 0.8)))
            kind = "deload"
        else:
            session = int(round(min(goal, base)))
            kind = "goal" if session >= goal and base < goal * 1.0001 and week > 1 else (
                "maintain" if session >= goal else "build")
            if session >= goal:
                kind = "maintain" if reached else "goal"
                reached = True
            base = max(base * (1 + rate), base + 1)
        out.append({"week": week, "session": session, "kind": kind})
    return out


def weeks_to_goal(cfg):
    if cfg["currentMinutes"] >= cfg["goalMinutes"]:
        return 0
    for row in _sessions(cfg, 104):
        if row["session"] >= cfg["goalMinutes"]:
            return row["week"]
    return 104


def plan(raw):
    cfg = validate(raw)
    rows = _sessions(cfg, cfg["weeks"])
    days = cfg["daysPerWeek"]
    total = sum(r["session"] for r in rows) * days
    alerts = []
    if cfg["weeks"] < 4:
        alerts.append({"code": "short_plan", "level": "medium"})
    if cfg["currentMinutes"] < 5:
        alerts.append({"code": "start_gentle", "level": "low"})
    if cfg["currentMinutes"] >= cfg["goalMinutes"]:
        alerts.append({"code": "already_at_goal", "level": "low"})
    return {
        "summary": {
            "startSession": rows[0]["session"],
            "finalSession": rows[-1]["session"],
            "peakSession": max(r["session"] for r in rows),
            "totalMinutes": total,
            "weeksToGoal": weeks_to_goal(cfg),
            "weeklyAtGoal": int(round(cfg["goalMinutes"])) * days,
        },
        "items": [{"code": "week", "arg": r["week"],
                   "value": f"{r['session']} min x {days}", "note": r["kind"]}
                  for r in rows],
        "alerts": alerts,
        "weeks": rows,
        "config": cfg,
    }


def grafico_svg():
    """Deterministic SVG staircase from the demo plan."""
    result = plan(dict(DEMO_INPUT))
    rows = result["weeks"]
    peak = max(r["session"] for r in rows)
    width, height, base_y, top = 920, 420, 360, 70
    slot = (width - 80) // len(rows)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" font-family="sans-serif">',
        f'<rect width="{width}" height="{height}" fill="#070a24"/>',
        '<text x="24" y="40" fill="#eef2ff" font-size="22" font-weight="bold">'
        'ARA 1114 · Demo weekly staircase (min/session)</text>',
    ]
    for i, r in enumerate(rows):
        h = int((base_y - top) * r["session"] / peak)
        x = 40 + i * slot
        color = "#a78bfa" if r["kind"] == "deload" else "#38bdf8"
        parts.append(f'<rect x="{x}" y="{base_y - h}" width="{slot - 10}" height="{h}" rx="8" fill="{color}"/>')
        parts.append(f'<text x="{x + (slot - 10) // 2}" y="{base_y - h - 8}" fill="#eef2ff" '
                     f'font-size="15" text-anchor="middle">{r["session"]}</text>')
        parts.append(f'<text x="{x + (slot - 10) // 2}" y="{base_y + 22}" fill="#a5b4d4" '
                     f'font-size="13" text-anchor="middle">{r["week"]}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
