#!/usr/bin/env python3
"""Preflight for a Product Design run (stdlib only). Exit 0 = ready to start.

usage: python departments/product-design/scripts/preflight.py [--active F:/agency/.claude] [--port 8780]

Checks:
 1. source (departments/product-design/.claude) and the active copy have identical agents/ and skills/
 2. validate_agents.py passes on the active copy
 3. the linter unit tests pass
 4. launch.json defines design-mockups and the mockup server answers on the port
It cannot see which agent types THIS session has loaded. Do that by hand: ask for the
agent list and confirm all 12 names appear (design-lead ... visual-critic, visual-designer) before starting.
"""
import argparse, filecmp, subprocess, sys, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEPT = HERE.parent


AGENCY_ITEMS = set()


def same_tree(a: Path, b: Path):
    problems = []
    if not a.exists() or not b.exists():
        return [f"missing folder: {a if not a.exists() else b}"]
    left = {p.relative_to(a) for p in a.rglob("*") if p.is_file()}
    right = {p.relative_to(b) for p in b.rglob("*") if p.is_file()}
    for p in sorted(left - right): problems.append(f"only in source: {p}")
    for p in sorted(right - left):
        if (Path(b.name) / p) not in AGENCY_ITEMS: problems.append(f"only in active: {p}")
    for p in sorted(left & right):
        if not filecmp.cmp(a / p, b / p, shallow=False): problems.append(f"differs: {p}")
    return problems


def agency_paths():
    """Relative paths of the agency-level items (departments/agency-tools), which the active copy also holds."""
    base = DEPT.parent / "agency-tools" / ".claude"
    return {p.relative_to(base) for p in base.rglob("*") if p.is_file()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--active", default=str(DEPT.parent.parent / ".claude"))
    ap.add_argument("--port", type=int, default=8780)
    args = ap.parse_args()
    active = Path(args.active); src = DEPT / ".claude"
    AGENCY_ITEMS.update(agency_paths())
    ok = True

    probs = same_tree(src / "agents", active / "agents") + same_tree(src / "skills", active / "skills")
    print(f"[1] source == active copy: {'OK' if not probs else 'FAIL'}")
    for p in probs: print("    ", p)
    ok &= not probs

    r = subprocess.run([sys.executable, str(HERE / "validate_agents.py"), str(active)], capture_output=True, text=True)
    print(f"[2] validate_agents: {r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr.strip()}")
    ok &= r.returncode == 0

    r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", str(DEPT / "tests")], capture_output=True, text=True)
    last = (r.stderr.strip().splitlines() or ["?"])[-1]
    print(f"[3] linter tests: {last}")
    ok &= r.returncode == 0

    launch = active / "launch.json"
    has = launch.exists() and "design-mockups" in launch.read_text(encoding="utf-8")
    print(f"[4a] launch.json has design-mockups: {'OK' if has else 'FAIL'}")
    ok &= has
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{args.port}/mockups/index.html", timeout=3) as resp:
            print(f"[4b] mockup server on {args.port}: OK (HTTP {resp.status})")
    except Exception as e:
        print(f"[4b] mockup server on {args.port}: NOT RUNNING ({e.__class__.__name__}); start it with preview_start design-mockups")
        ok = False

    print("MANUAL: confirm this session lists all 12 agent types (design-lead, discovery-interviewer, design-researcher, "
          "design-critic, requirements-analyst, ux-designer, content-designer, ui-designer, accessibility-reviewer, "
          "design-qa, visual-critic, visual-designer). If one is 'not found', stop and tell the human.")
    print("PREFLIGHT:", "READY" if ok else "NOT READY")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
