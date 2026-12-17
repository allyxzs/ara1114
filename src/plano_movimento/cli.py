"""CLI: demo | plan <file> | grafico <path> | serve | --version."""
import json
import sys

from . import __version__
from .core import DEMO_DATE, DEMO_INPUT, grafico_svg, plan
from .server import PORT, serve


def _print(result, title):
    s = result["summary"]
    cfg = result["config"]
    print(title)
    print(f"Start {s['startSession']} min/session x {cfg['daysPerWeek']} days/week "
          f"-> final week {s['finalSession']} min · peak {s['peakSession']} min")
    print(f"Total plan minutes: {s['totalMinutes']} · est. weeks to goal: {s['weeksToGoal']} "
          f"· weekly minutes at goal: {s['weeklyAtGoal']}")
    for row in result["weeks"]:
        print(f"  Week {row['week']:>2}: {row['session']:>3} min x {cfg['daysPerWeek']} ({row['kind']})")
    for alert in result["alerts"]:
        print(f"  [{alert['level']}] {alert['code']}")
    print("General gradual-activity planning only — not medical advice.")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd = argv[0] if argv else "demo"
    try:
        if cmd in ("--version", "version"):
            print(f"ara1114 {__version__}")
        elif cmd == "demo":
            _print(plan(dict(DEMO_INPUT)),
                   f"ARA 1114 Daily Movement Plan — demo (fictional plan) ({DEMO_DATE})")
        elif cmd == "plan":
            if len(argv) < 2:
                print("usage: ara1114 plan <plano.json>", file=sys.stderr)
                return 2
            with open(argv[1], encoding="utf-8") as fh:
                _print(plan(json.load(fh)), "ARA 1114 Daily Movement Plan — your plan")
        elif cmd == "grafico":
            path = argv[1] if len(argv) > 1 else "assets/grafico.svg"
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(grafico_svg())
            print(path)
        elif cmd == "serve":
            serve(PORT)
        else:
            print("usage: ara1114 [demo|plan <file>|grafico <path>|serve|--version]", file=sys.stderr)
            return 2
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0
