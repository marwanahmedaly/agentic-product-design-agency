#!/usr/bin/env python3
"""Mechanical gate for the Product Design department (stdlib only).

usage: python scripts/design_lint.py <workspace> [--final] [--json]

Checks traceability (R-/S-/F- ids), screen states, copy keys, token contrast, mockup HTML
accessibility basics, self-containment and pattern-card evidence. Exit code 0 = no errors.
Since 2026-12-07 (fix 9) also: user outcomes in the brief and on every requirement, the reference set in
02_sources.md, flow-test files and their copy keys, review ids in handoff files, and task budgets that disagree
with 00_strategy.md. Each check runs only when its files exist.
--final additionally requires every handoff file to exist, a flow test for every flow, and handoff files free of
review ids.
"""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path

STATES4 = ("default", "empty", "loading", "error")
FINAL_FILES = ["01_brief.md", "01_decision_log.md", "01_assumptions.md", "03_requirements.md", "04_flows.md",
               "04_screens.md", "05_content.md", "07_a11y.md", "design-system/tokens.json",
               "design-system/tokens.css", "mockups/index.html", "99_final_report.md",
               "08_user_test_kit.md", "12_dev_spec.md"]
HANDOFF_TEXT = ["03_requirements.md", "04_flows.md", "04_screens.md", "05_content.md", "06_visual_direction.md",
                "12_dev_spec.md", "design-system/components.md"]
REVIEW_REF = re.compile(r"\b(?:V|W|C|A11Y)-\d+\b|\b0[789]_[A-Za-z0-9_]+\.md\b")
BUDGET_NUM = re.compile(r"\b(\d+)\s*taps?\b|\b(?:budget|at most|limit(?: of)?)\s*(?:is\s*)?(\d+)\b(?!\s*(?:%|[a-su-z]))", re.I)
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
PLACEHOLDER = re.compile(r"lorem ipsum|\bTBD\b|\bTODO\b|\bXXX\b", re.I)
LINK_ROLES_BANNED = {"radio", "checkbox", "radiogroup", "switch"}
JS_FORBIDDEN = re.compile(r"\b(fetch|XMLHttpRequest|WebSocket|EventSource|sendBeacon|localStorage|sessionStorage|indexedDB|importScripts|eval)\b|\bimport\s*\(|location\.(search|href|assign|replace)\s*=|document\.cookie", re.I)
EXTERNAL = re.compile(r"^\s*(https?:)?//", re.I)


class Report:
    def __init__(self): self.errors, self.warnings = [], []
    def err(self, where, msg): self.errors.append(f"ERROR {where}: {msg}")
    def warn(self, where, msg): self.warnings.append(f"WARN  {where}: {msg}")


def read(p):
    return p.read_text(encoding="utf-8") if p.exists() else None


def split_top(s):
    """split on commas that are not inside parentheses"""
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch == "(": depth += 1
        elif ch == ")": depth = max(0, depth - 1)
        if ch == "," and depth == 0: out.append(cur.strip()); cur = ""
        else: cur += ch
    if cur.strip(): out.append(cur.strip())
    return out


def sections(text, prefix):
    """yield (id, body) for headings like '## S-01 ...' or '### R-001 ...'"""
    pat = re.compile(rf"^#{{2,3}}\s+({prefix}-\d+)\b.*$", re.M)
    ms = list(pat.finditer(text))
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(text)
        yield m.group(1), text[m.end():end]


def ids_in(s, prefix): return set(re.findall(rf"{prefix}-\d+", s))


def lum(hexcol):
    h = hexcol.lstrip("#")
    if len(h) == 3: h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = self.title = self.viewport = False
        self.h1 = 0; self.body = {}; self.states = []; self.stack = []
        self.copy = []          # (key, text)
        self.problems = []      # (msg)
        self.labels_for = set(); self.controls = []; self.in_label = 0
        self.open_copy = []     # [tag, key, text, depth]
        self.open_named = []    # [tag, attrs, text]
        self.text_all = []; self.in_title = False
        # per-state landmark tracking
        self.main_depth = 0; self.cur_state = None; self.state_stack = []
        self.state_main = {}; self.state_h1 = {}; self.state_enclosed = {}
        self.main_total = 0; self.h1_outside = 0
        self.scripts = []; self.in_script = False; self.script_buf = ""
        self.copy_ar = []; self.copy_no_ar = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html": self.lang = bool(a.get("lang"))
        if tag == "title": self.in_title = True; self.title = True
        if tag == "meta" and a.get("name") == "viewport": self.viewport = True
        if tag == "h1": self.h1 += 1
        is_h1 = tag == "h1" or (a.get("role") == "heading" and a.get("aria-level") == "1")
        if tag == "main":
            self.main_total += 1
            if self.cur_state is not None: self.state_main[self.cur_state] = self.state_main.get(self.cur_state, 0) + 1
        if is_h1:
            if self.cur_state is not None: self.state_h1[self.cur_state] = self.state_h1.get(self.cur_state, 0) + 1
            else: self.h1_outside += 1
        if a.get("data-copy"):
            if "data-ar" in a: self.copy_ar.append((a["data-copy"], re.sub(r"\s+", " ", a["data-ar"]).strip()))
            else: self.copy_no_ar.append(a["data-copy"])
        if tag == "a" and a.get("role") in LINK_ROLES_BANNED:
            self.problems.append(f"<a role={a.get('role')}> promises behaviour a link cannot honour (use a native input or a plain link with aria-current)")
        if tag == "script":
            if "src" in a: self.problems.append("<script src> is not allowed: scripts must be inline")
            self.in_script = True; self.script_buf = ""
        if tag == "body": self.body = a
        if tag == "section" and a.get("data-state"):
            self.states.append(a["data-state"])
        if tag == "label":
            self.in_label += 1
            if a.get("for"): self.labels_for.add(a["for"])
        if tag in ("link", "script", "img", "source", "iframe") :
            for k in ("src", "href"):
                if k in a and EXTERNAL.match(a[k] or ""): self.problems.append(f"external reference <{tag} {k}={a[k]}>")
        if tag == "img" and "alt" not in a: self.problems.append("<img> without alt")
        if tag in ("input", "select", "textarea") and a.get("type") not in ("hidden", "submit", "button", "reset", "image"):
            named = bool(a.get("aria-label") or a.get("aria-labelledby") or self.in_label)
            self.controls.append((a.get("id"), named))
        try:
            if "tabindex" in a and int(a["tabindex"]) > 0: self.problems.append(f"tabindex={a['tabindex']} (>0)")
        except ValueError: pass
        if re.search(r"#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(", a.get("style", "")): self.problems.append("hard-coded colour in style attribute")
        if tag in ("button", "a") or (tag == "div" and a.get("role") == "button"):
            self.open_named.append([tag, a, ""])
        if tag not in VOID:
            self.stack.append(tag)
            if tag == "main": self.main_depth += 1
            is_state = tag == "section" and bool(a.get("data-state"))
            self.state_stack.append((tag, a.get("data-state") if is_state else None))
            if is_state:
                name = a["data-state"]
                # disambiguate duplicate names
                base = name; n = 2
                while name in self.state_main or name in self.state_enclosed: name = f"{base}#{n}"; n += 1
                self.state_enclosed[name] = 1 if self.main_depth > 0 else 0
                self.state_main[name] = 0; self.state_h1[name] = 0
                self.cur_state = name; self.state_stack[-1] = (tag, name)
            if a.get("data-copy"): self.open_copy.append([len(self.stack), a["data-copy"], ""])

    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
        if tag == "script" and self.in_script:
            self.in_script = False; self.scripts.append(self.script_buf)
        if tag == "label": self.in_label = max(0, self.in_label - 1)
        if tag in ("button", "a") and self.open_named and self.open_named[-1][0] == tag:
            t, a, txt = self.open_named.pop()
            if not txt.strip() and not (a.get("aria-label") or a.get("aria-labelledby")):
                self.problems.append(f"<{t}> has no text or aria-label")
        if tag in VOID: return
        if self.open_copy and self.open_copy[-1][0] == len(self.stack):
            _, key, text = self.open_copy.pop(); self.copy.append((key, re.sub(r"\s+", " ", text).strip()))
        if self.stack:
            self.stack.pop()
            t, st = self.state_stack.pop() if self.state_stack else (None, None)
            if t == "main": self.main_depth = max(0, self.main_depth - 1)
            if st is not None:
                self.cur_state = next((n for (_, n) in reversed(self.state_stack) if n), None)

    def handle_data(self, data):
        self.text_all.append(data)
        if self.in_script: self.script_buf += data
        for o in self.open_copy: o[2] += data
        for o in self.open_named: o[2] += data


def check_tokens(root, rep):
    tj = read(root / "design-system" / "tokens.json")
    if tj is None: return {}
    try: tok = json.loads(tj)
    except Exception as e: rep.err("design-system/tokens.json", f"invalid JSON: {e}"); return {}
    colors = tok.get("colors", {})
    css = read(root / "design-system" / "tokens.css") or ""
    for name, val in colors.items():
        if not re.fullmatch(r"#[0-9a-fA-F]{3}|#[0-9a-fA-F]{6}", val): rep.err("tokens.json", f"colour '{name}' must be #rgb or #rrggbb, got {val}")
        if f"--color-{name}" not in css: rep.err("tokens.css", f"missing --color-{name}")
    if not tok.get("pairs"): rep.err("tokens.json", "no contrast pairs declared")
    for pair in tok.get("pairs", []):
        if len(pair) < 2 or pair[0] not in colors or pair[1] not in colors:
            rep.err("tokens.json", f"pair {pair} references an unknown colour"); continue
        kind = pair[2] if len(pair) > 2 else "normal"
        need = 3.0 if kind in ("large", "ui") else 4.5
        r = contrast(colors[pair[0]], colors[pair[1]])
        if r < need: rep.err("tokens.json", f"contrast {pair[0]} on {pair[1]} is {r:.2f}:1, needs {need}:1 ({kind})")
    return tok


def check_shared_ids(root, rep):
    """Q-, A-, D- ids are numbered by whoever adds one (no reserved ranges since fix 10, 2026-12-07),
    so two agents may pick the same number. An id is defined by a line whose first cell is the id."""
    seen = {}
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root).as_posix()
        if rel.startswith((".scratch/", "flow-tests/")): continue
        for n, line in enumerate((read(path) or "").splitlines(), 1):
            m = re.match(r"^\s*\|?\s*([QAD]-\d+)\s*\|", line)
            if m: seen.setdefault(m.group(1), []).append(f"{rel}:{n}")
    for ident, places in sorted(seen.items()):
        if len(places) > 1:
            rep.warn(places[0].split(":")[0], f"{ident} is written as an entry on {len(places)} lines ({', '.join(places[:3])}): "
                     "if these are different points, give the newer one the next free number; if it is the same point, keep one entry and refer to it by id")


def check_visual_board(root, rep):
    """The visual-designer's files (2026-12-07): a board of real linked images, a slop list, style tiles with sources."""
    board = root / "02_moodboard" / "index.html"
    if board.exists():
        html = read(board) or ""; w = "02_moodboard/index.html"
        imgs = re.findall(r"<img\b[^>]*>", html, re.I)
        if not imgs: rep.err(w, "the board has no images")
        no_alt = [i for i in imgs if not re.search(r'\balt\s*=\s*"[^"]+"', i, re.I)]
        if no_alt: rep.err(w, f"{len(no_alt)} images have no alt text")
        local = [i for i in imgs if not re.search(r'\bsrc\s*=\s*"https?://', i, re.I)]
        if local: rep.warn(w, f"{len(local)} images are not linked to their original URL (boards link, they do not download)")
        links = len(re.findall(r'<a\b[^>]*href\s*=\s*"https?://', html, re.I))
        if links < len(imgs): rep.err(w, f"{len(imgs)} images but only {links} source links: every image needs a visible source link")
        if not (root / "02_slop_list.md").exists(): rep.warn("02_slop_list.md", "the board exists but the slop list is missing")
    tiles = root / "06_style_tiles"
    if tiles.exists():
        for f in sorted(tiles.glob("*.html")):
            html = read(f) or ""; w = f"06_style_tiles/{f.name}"
            if not re.search(r"Sources", html): rep.err(w, "no Sources block")
            elif not re.search(r'href\s*=\s*"https?://', html, re.I): rep.err(w, "the Sources block links no board image")


def check_fix9(root, rep, stats, final, flows, deck):
    """Reference set, flow tests, review ids in the handoff, task budgets (added 2026-12-07)."""
    gate = rep.err if final else rep.warn
    # Reference set: 3 leading products, each with a URL, in 02_sources.md
    sources = read(root / "02_sources.md")
    if sources:
        m = re.search(r"^#{2,3}\s*Reference set\b.*$([\s\S]*?)(?=^#{1,3}\s|\Z)", sources, re.M | re.I)
        if not m: rep.err("02_sources.md", "no '## Reference set' section (the 3 leading products)")
        else:
            products = [l for l in m.group(1).splitlines()
                        if l.strip() and not l.lstrip().startswith(("-", "*", ">", "|")) and re.search(r"https?://", l)]
            if len(products) < 3: rep.err("02_sources.md", f"Reference set names {len(products)} product(s) with a URL, needs 3")
            stats["reference_products"] = len(products)
    # Flow tests: one test per flow; every copy key a test uses exists in the deck
    F = [m.group(1) for m in re.finditer(r"^#{2,3}\s+(F-\d+)\b", flows or "", re.M)]
    tdir = root / "flow-tests"
    if F and (root / "mockups").exists():
        tested = set()
        if not tdir.exists(): gate("flow-tests", "no flow-tests folder: design-qa mode T writes one test per flow")
        else:
            try: listed = set(json.loads((tdir / "index.json").read_text(encoding="utf-8")))
            except Exception: listed = None; rep.err("flow-tests/index.json", "missing or not a JSON list")
            for f in sorted(tdir.glob("*.json")):
                if f.name == "index.json": continue
                w = f"flow-tests/{f.name}"
                try: t = json.loads(f.read_text(encoding="utf-8"))
                except Exception as e: rep.err(w, f"not valid JSON: {e}"); continue
                if listed is not None and f.name not in listed: rep.warn(w, "not listed in index.json, so the runner skips it")
                if t.get("flow"): tested.add(t["flow"])
                keys = set()
                for s in t.get("steps", []):
                    if s.get("copy"): keys.add(s["copy"])
                    for k in ("visible", "hidden"): keys.update((s.get("expect") or {}).get(k, []))
                for fo in t.get("fold", []): keys.update(fo.get("visible", []))
                if deck:
                    for k in sorted(keys - set(deck)): rep.err(w, f"copy key '{k}' is not in 05_content.md (stale test?)")
            for fid in F:
                if fid not in tested: gate("flow-tests", f"{fid} has no flow test")
        stats["flow_tests"] = f"{len(set(F) & tested)}/{len(F)}"
    # Clean handoff: no review ids or review file names a developer can't read
    for name in HANDOFF_TEXT:
        text = read(root / name)
        if not text: continue
        hits = REVIEW_REF.findall(text)
        if hits:
            first = ", ".join(sorted(set(hits))[:5])
            gate(name, f"cites {len(hits)} review id(s) or review file(s) a developer cannot read (first: {first}); state the decision itself")
    # Task budgets: a T-id must not get a tap number elsewhere that 00_strategy.md does not give it
    strategy = read(root / "00_strategy.md")
    budgets = {}
    for m in re.finditer(r"^\s*\|?\s*(T\d+)\s*\|[^|\n]*\|(.+)$", strategy or "", re.M):
        budgets[m.group(1)] = {int(n) for n in re.findall(r"\b\d+\b", m.group(2))}
    if budgets:
        for name in ["03_requirements.md", "04_flows.md", "04_screens.md", "05_content.md", "12_dev_spec.md"]:
            text = read(root / name)
            for line in (text or "").splitlines():
                tids = [t for t in re.findall(r"\b(T\d+)\b", line) if t in budgets]
                if len(tids) != 1: continue      # one task per line, or the numbers can't be attributed
                nums = {int(a or b) for a, b in BUDGET_NUM.findall(line)}
                odd = sorted(nums - budgets[tids[0]])
                if odd: rep.warn(name, f"{tids[0]} given {', '.join(map(str, odd))} here, but 00_strategy.md says {', '.join(map(str, sorted(budgets[tids[0]])))}: state the budget once and refer to it")


def lint(root: Path, final=False):
    rep = Report(); stats = {}
    if final:
        for f in FINAL_FILES:
            if not (root / f).exists(): rep.err(f, "required handoff file missing")
    req = read(root / "03_requirements.md"); screens = read(root / "04_screens.md")
    flows = read(root / "04_flows.md"); content = read(root / "05_content.md")
    O = set()   # user outcomes from the brief (fix 9)
    brief = read(root / "01_brief.md")
    if brief:
        m = re.search(r"^#{2,3}\s*User outcomes\b.*$([\s\S]*?)(?=^#{1,3}\s|\Z)", brief, re.M | re.I)
        if not m: rep.err("01_brief.md", "no '## User outcomes' section (3 to 5 O- outcomes)")
        else:
            O = set(re.findall(r"^\s*(O-\d+)\b", m.group(1), re.M))
            if not 3 <= len(O) <= 5: rep.err("01_brief.md", f"needs 3 to 5 user outcomes (O-01 ...), found {len(O)}")
        stats["outcomes"] = len(O)
    R, Rmust = set(), set()
    if req:
        seen = set(); served = set()
        for rid, body in sections(req, "R"):
            if rid in seen: rep.err("03_requirements.md", f"duplicate id {rid}")
            seen.add(rid)
            if not re.search(r"^Source:\s*\S", body, re.M): rep.err("03_requirements.md", f"{rid} has no Source")
            if not re.search(r"^- \[[ x]\]", body, re.M): rep.err("03_requirements.md", f"{rid} has no acceptance checks")
            if re.search(r"^Priority:\s*must", body, re.M | re.I): Rmust.add(rid)
            if O:
                om = re.search(r"^Outcome:\s*(.*)$", body, re.M)
                if not om or not om.group(1).strip(): rep.err("03_requirements.md", f"{rid} has no Outcome line")
                elif re.match(r"none\b", om.group(1).strip(), re.I): rep.warn("03_requirements.md", f"{rid} serves no outcome (Outcome: none) - is it needed?")
                else:
                    oids = ids_in(om.group(1), "O")
                    if not oids: rep.err("03_requirements.md", f"{rid} Outcome line names no O- id")
                    for o in sorted(oids - O): rep.err("03_requirements.md", f"{rid} names unknown outcome {o}")
                    served |= oids & O
        R = seen
        for o in sorted(O - served): rep.warn("03_requirements.md", f"outcome {o} is served by no requirement")
    S = {}      # id -> {"reqs": set, "states": {name: bool_applicable}}
    if screens:
        for sid, body in sections(screens, "S"):
            if sid in S: rep.err("04_screens.md", f"duplicate id {sid}")
            m = re.search(r"^Requirements:\s*(.+)$", body, re.M)
            reqs = ids_in(m.group(1), "R") if m else set()
            if not reqs: rep.err("04_screens.md", f"{sid} cites no requirement")
            for r in reqs - R if R else set(): rep.err("04_screens.md", f"{sid} cites unknown {r}")
            m = re.search(r"^States:\s*(.+)$", body, re.M)
            states = {}
            if not m: rep.err("04_screens.md", f"{sid} has no States line")
            else:
                for ent in split_top(m.group(1)):
                    name = re.match(r"[a-z\-]+", ent.strip().lower())
                    if name: states[name.group(0)] = "n/a" not in ent.lower()
                for s4 in STATES4:
                    if s4 not in states: rep.err("04_screens.md", f"{sid} does not address state '{s4}' (list it or write 'n/a: reason')")
            S[sid] = {"reqs": reqs, "states": states}
        covered = set().union(*[v["reqs"] for v in S.values()]) if S else set()
        for r in sorted(Rmust - covered): rep.err("04_screens.md", f"must-requirement {r} is not covered by any screen")
        stats.update(screens=len(S), requirements_total=len(R), requirements_covered=len(R & covered))
    if flows:
        heads = list(re.finditer(r"^#{2,3}\s+(F-\d+)\b(.*)$", flows, re.M))
        for m in heads:
            ids = ids_in(m.group(2), "R")
            if not ids: rep.err("04_flows.md", f"{m.group(1)} has no 'Serves:' requirement ids")
            for r in (ids - R if R else set()): rep.err("04_flows.md", f"{m.group(1)} cites unknown {r}")
        stats["flows"] = len(heads)
    deck = {}; deck_ar = {}
    if content:
        ar_mode = False
        for line in content.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.strip().startswith("|") else []
            if len(cells) >= 2 and cells[0].lower() == "key":
                ar_mode = len(cells) >= 3 and cells[2].lower() == "ar"
                continue
            m = re.match(r"^\|\s*`?([A-Za-z0-9_.\-]+)`?\s*\|\s*(.+?)\s*\|", line)
            if m and m.group(1) not in ("key", "---") and not set(m.group(1)) <= set("-"):
                k = m.group(1)
                if k in deck: rep.err("05_content.md", f"duplicate key {k}")
                deck[k] = re.sub(r"\s+", " ", m.group(2)).strip()
                if ar_mode and len(cells) >= 3 and cells[2]: deck_ar[k] = re.sub(r"\s+", " ", cells[2]).strip()
        if PLACEHOLDER.search(content): rep.err("05_content.md", "placeholder text (lorem/TBD/TODO)")
        stats["copy_keys"] = len(deck)
        if deck_ar: stats["arabic_keys"] = len(deck_ar)
    check_tokens(root, rep)
    mdir = root / "mockups"
    if mdir.exists():
        files = sorted(mdir.glob("S-*.html"))
        if not files: rep.warn("mockups", "no S-*.html files yet")
        for sid in S:
            if not (mdir / f"{sid}.html").exists(): rep.err("mockups", f"no mockup file for {sid}")
        for f in files:
            w = f"mockups/{f.name}"; txt = f.read_text(encoding="utf-8"); p = Page()
            try: p.feed(txt)
            except Exception as e: rep.err(w, f"HTML parse failure: {e}"); continue
            if not p.lang: rep.err(w, "<html> lacks lang")
            if not p.title: rep.err(w, "missing <title>")
            if not p.viewport: rep.err(w, "missing viewport meta")
            if p.states:
                for st in p.state_main:
                    mains = p.state_main[st] + p.state_enclosed[st]
                    heads = p.state_h1[st] + p.h1_outside
                    label = st.split("#")[0]
                    if mains != 1: rep.err(w, f"state '{label}' needs exactly one <main> landmark, found {mains}")
                    if heads != 1: rep.err(w, f"state '{label}' needs exactly one level-1 heading (h1 or role=heading aria-level=1), found {heads}")
            else:
                if p.h1 != 1: rep.err(w, f"needs exactly one <h1>, found {p.h1}")
                if p.main_total != 1: rep.err(w, f"needs exactly one <main>, found {p.main_total}")
            for sc in p.scripts:
                m = JS_FORBIDDEN.search(sc)
                if m: rep.err(w, f"script uses forbidden API '{m.group(0)}' (prototype scripts may not use network, storage, eval or rewrite the URL)")
            if re.search(r"lorem ipsum", txt, re.I): rep.err(w, "placeholder text")
            if re.search(r"<style[^>]*>[^<]*(#[0-9a-fA-F]{3,8}\b|rgba?\()", txt, re.I | re.S): rep.err(w, "hard-coded colour in <style> (use var(--color-...))")
            for pr in p.problems: rep.err(w, pr)
            for cid, named in p.controls:
                if not named and not (cid and cid in p.labels_for): rep.err(w, f"form control{' #' + cid if cid else ''} has no label")
            sid = p.body.get("data-screen")
            if sid != f.stem: rep.err(w, f"body data-screen='{sid}' should be '{f.stem}'")
            elif S and sid not in S: rep.err(w, f"{sid} is not in 04_screens.md")
            elif sid in S:
                have = ids_in(p.body.get("data-req", ""), "R")
                if have != S[sid]["reqs"]: rep.err(w, f"data-req {sorted(have)} differs from 04_screens.md {sorted(S[sid]['reqs'])}")
                for name, applic in S[sid]["states"].items():
                    if applic and name not in p.states: rep.err(w, f"missing <section data-state='{name}'>")
            if deck_ar:
                for key, ar in p.copy_ar:
                    if key in deck_ar and ar != deck_ar[key]: rep.err(w, f"data-ar for '{key}' differs from the Arabic text in the deck")
                missing = sorted({k for k in p.copy_no_ar if k in deck_ar})
                if missing: rep.err(w, f"{len(missing)} data-copy elements have no data-ar although the deck has Arabic (first: {missing[0]})")
            for key, text in p.copy:
                if deck and key not in deck: rep.err(w, f"data-copy key '{key}' not in 05_content.md")
                elif deck and text and text != deck[key]: rep.err(w, f"copy '{key}' text differs from deck")
        if not (mdir / "index.html").exists() and files: rep.err("mockups", "index.html missing")
    pdir = root / "02_patterns"
    if pdir.exists():
        cards = sorted(pdir.glob("P-*.md"))
        for c in cards:
            t = c.read_text(encoding="utf-8"); w = f"02_patterns/{c.name}"
            if len(re.findall(r"https?://\S+", t)) < 2: rep.err(w, "needs at least 2 example URLs")
            if not re.search(r"^Verdict:\s*(adopt|adapt|avoid)\b", t, re.M | re.I): rep.err(w, "missing 'Verdict: adopt|adapt|avoid'")
            if not re.search(r"observed|reported|inferred", t, re.I): rep.err(w, "no evidence label (observed/reported/inferred)")
        stats["pattern_cards"] = len(cards)
    check_fix9(root, rep, stats, final, flows, deck)
    check_shared_ids(root, rep)
    check_visual_board(root, rep)
    stats.update(errors=len(rep.errors), warnings=len(rep.warnings))
    return rep, stats


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    if not args: print(__doc__); return 2
    root = Path(args[0])
    if not root.is_dir(): print(f"not a directory: {root}"); return 2
    rep, stats = lint(root, final="--final" in argv)
    if "--json" in argv:
        print(json.dumps({"stats": stats, "errors": rep.errors, "warnings": rep.warnings}, indent=1))
    else:
        for line in rep.errors + rep.warnings: print(line)
        print(f"lint: {stats['errors']} errors, {stats['warnings']} warnings | " +
              ", ".join(f"{k}={v}" for k, v in stats.items() if k not in ("errors", "warnings")))
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
