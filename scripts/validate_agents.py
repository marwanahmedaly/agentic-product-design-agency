#!/usr/bin/env python3
"""Checks every agent and skill file against docs/agent-authoring-standard.md. Exit 0 = all pass.
usage: python scripts/validate_agents.py [claude_dir]   (default: .claude)"""
import re, sys
from pathlib import Path

SECTIONS = ["# Role", "# Inputs", "# Outputs", "# Procedure", "# Boundaries", "# Done when", "# Escalate when"]
READ_ONLY = {"design-critic", "accessibility-reviewer", "design-qa", "visual-critic"}   # must not have Edit
HUB = "design-lead"


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m: return None, text
    fm = {}; key = None
    for line in m.group(1).splitlines():
        if re.match(r"^\s+-\s+", line) and key:
            fm[key] = (fm[key] + "," if fm[key] else "") + line.strip()[1:].strip(); continue
        k, _, v = line.partition(":")
        if _: key = k.strip(); fm[key] = v.split(" #")[0].strip().strip("[]")
    return fm, m.group(2)


AGENCY = Path(__file__).resolve().parents[2] / "agency-tools" / ".claude"   # agency-level items, not part of this team


def agency_names(kind):
    pattern = "agents/*.md" if kind == "agent" else "skills/*/SKILL.md"
    return {(p.stem if kind == "agent" else p.parent.name) for p in AGENCY.glob(pattern)}


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".claude")
    errs = []; skills = {}
    own_agents, own_skills = agency_names("agent"), agency_names("skill")
    for sk in sorted((root / "skills").glob("*/SKILL.md")):
        if sk.parent.name in own_skills:
            skills[sk.parent.name] = sk; continue
        fm, body = frontmatter(sk.read_text(encoding="utf-8").replace("\r\n", "\n"))
        w = f"skills/{sk.parent.name}"
        if not fm: errs.append(f"{w}: no frontmatter"); continue
        skills[fm.get("name")] = sk
        if fm.get("name") != sk.parent.name: errs.append(f"{w}: name must equal folder")
        if not re.fullmatch(r"[a-z0-9-]{1,64}", fm.get("name", "")) or re.search(r"claude|anthropic", fm.get("name", "")): errs.append(f"{w}: bad name")
        d = fm.get("description", "")
        if not d or len(d) > 1024: errs.append(f"{w}: description missing or over 1024 chars ({len(d)})")
        if re.match(r"(I |You |We )", d): errs.append(f"{w}: description must be third person")
        if len(body.splitlines()) > 500: errs.append(f"{w}: body over 500 lines")
    for ag in sorted((root / "agents").glob("*.md")):
        if ag.stem in own_agents: continue
        fm, body = frontmatter(ag.read_text(encoding="utf-8").replace("\r\n", "\n")); w = f"agents/{ag.name}"
        if not fm: errs.append(f"{w}: no frontmatter"); continue
        name = fm.get("name", "")
        if name != ag.stem: errs.append(f"{w}: name must equal filename")
        d = fm.get("description", "")
        if len(d) < 60 or len(d) > 500: errs.append(f"{w}: description should be 60-500 chars ({len(d)})")
        if not re.search(r"\b(Use|use)\b", d): errs.append(f"{w}: description must say when to use the agent")
        tools = [t.strip() for t in fm.get("tools", "").split(",") if t.strip()]
        if not tools: errs.append(f"{w}: tools must be listed explicitly (least privilege)")
        if ("Agent" in tools) != (name == HUB): errs.append(f"{w}: only {HUB} may have the Agent tool")
        if name in READ_ONLY and ({"Edit"} & set(tools)): errs.append(f"{w}: independent reviewer must not have Edit")
        if "Bash" in tools and name not in ("design-lead", "ui-designer", "accessibility-reviewer"): errs.append(f"{w}: Bash not justified for this role")
        for s in re.findall(r"[\w-]+", fm.get("skills", "").strip("[]").replace(",", " ")):
            if s not in skills: errs.append(f"{w}: skill '{s}' does not exist")
        if "design-team-protocol" not in fm.get("skills", ""): errs.append(f"{w}: must preload design-team-protocol")
        for sec in SECTIONS:
            if sec not in body: errs.append(f"{w}: missing section '{sec}'")
        if len(body.splitlines()) > 120: errs.append(f"{w}: body over 120 lines")
        if not fm.get("maxTurns"): errs.append(f"{w}: set maxTurns as a runaway guard")
    n_agents = len([a for a in (root / "agents").glob("*.md") if a.stem not in own_agents])
    if n_agents != 12: errs.append(f"expected 12 agents, found {n_agents}")
    for e in errs: print("ERROR", e)
    print(f"validate: {len(errs)} errors | agents={n_agents} skills={len(skills)}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
