# Agentic Product Design Agency

**A team of 12 AI agents that turns a client's vague idea into a clickable, buildable design, with a human approving every big decision.**

Built by [Marwan Aly](https://www.linkedin.com/in/marwan-aly-b5a26b21a) with [Claude Code](https://claude.com/claude-code). I'm looking for **Forward Deployed Engineer** roles.

![Cash reconciliation screen designed by the agents](docs/img/cash-reconciliation.png)

<p><img src="docs/img/manager-home.png" alt="Manager home screen" width="62%" valign="top"> <img src="docs/img/courier-list.png" alt="Courier's parcel list on a phone" width="30%" valign="top"></p>

*Screens from a trial run for a **simulated** client, a parcel delivery company.*

## In 60 seconds

| | |
|---|---|
| **Problem** | Clients rarely know exactly what they want, and AI tools happily build the wrong thing, then say it's done. |
| **My answer** | Work like a real design agency: interview first, write testable requirements, get approval, design, then check the work independently. |
| **Evidence** | In the latest trial: **33 screens**, **93 numbered requirements** (87 covered), and a final report that says plainly what is still broken. |

## What this shows about how I work

| A forward deployed engineer has to | Where to see it here |
|---|---|
| Turn a vague request into clear requirements | A [discovery interview agent](.claude/agents/discovery-interviewer.md), then a [brief](trials/trial-2-v2/01_brief.md) with decisions and assumptions written down |
| Keep the customer in control | Approval gates; late changes of mind go back to the client instead of being applied silently |
| Not trust "done" | Separate reviewer agents, a browser re-check after fixes, and a [design linter](scripts/design_lint.py) with tests |
| Hand over to engineers | Design tokens, mockups, requirement IDs traced to screens, and a test that a fresh agent can understand the handoff |
| Report cost and results honestly | A [comparison of two versions](trials/COMPARISON_trial1_vs_trial2.md), including what did not improve |

## How it works

```
Interview -> [client approves] -> Research -> Requirements -> [client approves]
  -> UX and copy -> Design directions -> [client picks] -> Screens
  -> Accessibility, QA and visual review -> Fixes -> Re-check -> [client approves] -> Handoff
```

One lead agent coordinates the others. Each agent owns its own files, and separate agents review the work. Full roles and rules are in the [department manual](docs/department-manual.md).

## Honest status

- Both trials used a **simulated client**. No real customer has used this yet.
- In both trials the client approval gates after the brief were waived.
- The latest trial ended with **3 major defects open**, and the system escalated to a human instead of claiming success.
- The trial screens come from version 2 (11 agents). Version 3, including the 12th agent, has **not been tried in a real run**.
- The Arabic text is provisional until a native speaker reviews it.
- Trials are costly: version 2 used about three times the subagent tokens of version 1, for a larger scope.

## Try it

See the trial mockups:

```bash
python -m http.server 8782 --bind 127.0.0.1 --directory trials/trial-2-v2
# open http://localhost:8782/mockups/index.html
```

Run the checks (Python only, 49 tests):

```bash
python -m unittest discover -s tests
python scripts/validate_agents.py .claude
```

Run the team (needs Claude Code): in this folder, start with `claude --agent discovery-interviewer`.

## What's inside

| Folder | Contents |
|---|---|
| [`.claude/agents`](.claude/agents) | The 12 agents |
| [`.claude/skills`](.claude/skills) | The 13 playbooks they follow |
| [`scripts`](scripts) | Design linter, flow-test runner, agent validator |
| [`tests`](tests) | Tests for the checks |
| [`trials`](trials) | The files from two full runs (raw session logs left out) |
| [`taste-deck`](taste-deck) | Side-by-side pairs a client picks from to show their taste |

Sister project: [Agentic Software Agency](https://github.com/marwanahmedaly/agentic-software-agency).
