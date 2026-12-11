# 🎨 Agentic Product Design Agency

> **The screen said "No differences." The numbers above it said 50.00 was missing. Right below sat a button that locks the day for good.**
> My QA agent caught it. This repo is the design agency I built so that AI can't just *say* it's done.

**12 AI agents** take a client from a vague idea to a clickable design, with a human approving the big decisions.
Built by **[Marwan Aly](https://www.linkedin.com/in/marwan-aly-b5a26b21a)** with [Claude Code](https://claude.com/claude-code). **Open to Forward Deployed Engineer roles.**

![Latest trial: 12 agents, 33 screens, 93 requirements, about 7 of 61 fix claims caught as wrong](docs/img/scorecard.svg)

---

## 👀 What it designed

A delivery-office system for **Nile Express**, a *simulated* parcel company: office staff on desktop, couriers on phones, in English and Arabic.

![Cash reconciliation: a courier is 25.00 short and the screen asks the manager why](docs/img/cash-reconciliation.png)

<p>
<img src="docs/img/manager-home.png" alt="Manager home: the day's problems" width="64%" valign="top">
<img src="docs/img/courier-list.png" alt="Courier's parcel list on a phone" width="32%" valign="top">
</p>

<details>
<summary><b>The same screen in Arabic, right to left</b> (click to open)</summary>
<br>
<img src="docs/img/cash-reconciliation-ar.png" alt="Cash reconciliation in Arabic">
</details>

---

## 🧑‍💼 Meet the team

![Team chart](docs/img/team.svg)

Each agent is a short markdown file in [`.claude/agents`](.claude/agents), following playbooks in [`.claude/skills`](.claude/skills). Builders and checkers are different agents.

## 🔄 How a project runs

```mermaid
flowchart TD
    A[Interview the client] --> G1{{Client approves the brief}}
    G1 --> B[Research rival products]
    B --> C[Write testable requirements]
    C --> G2{{Client approves the scope}}
    G2 --> D[Flows, words, design directions]
    D --> G3{{Client picks a direction}}
    G3 --> E[Build clickable screens]
    E --> F[Accessibility, QA and visual review]
    F --> H[Fix]
    H --> I[Re-check every fix in the browser]
    I --> G4{{Client approves}}
    G4 --> J[Handoff to engineers]
```

## 🧱 The part that matters: "done" has to be proved

| Check | What it stops |
|---|---|
| 🤖 [**Design linter**](scripts/design_lint.py): plain code, no AI | requirements with no screen, missing error states, poor colour contrast, unlabelled inputs |
| 🖱️ **Click-through walkthrough** | screens that look right and behave wrong |
| 🔁 **Mandatory re-check** after fixes | "fixed" that isn't |
| 🙈 **Blind handoff test** | documents only the author can understand |
| 🧾 **Final report with claims** | a happy summary hiding open defects |

## 📊 Latest trial

| | |
|---|---|
| Delivered | 33 clickable screens, 28 flows, 93 requirements (87 traced to screens) |
| Mechanical gate | linter: 0 errors, 0 warnings |
| Visual quality | 7.1 / 10, scored by the agency's own visual critic |
| **Verdict** | **NOT READY**: 3 major defects still open, handed to a human |

That verdict is the feature. The agency could have called it finished. It wrote down [exactly what was broken](trials/trial-2-v2/99_final_report.md) instead.

## 🧠 What I learned

1. **Agents sound finished before they are.** On re-check, about 7 of 61 fix claims were wrong.
2. **Design three screens first.** Pattern mistakes showed up on 3 screens, not 21.
3. **Re-check after fixing.** It found 2 major defects that would have shipped unseen.
4. **A designer needs eyes.** The UI agent couldn't see its own work, so the next version gave it a browser.
5. **Quality costs.** Version 2 used about 3x the subagent tokens of version 1, with a bigger scope. [Full comparison](trials/COMPARISON_trial1_vs_trial2.md).

## 🙋 The honest bits

- The client is **simulated**. No real customer has used this yet.
- Client approvals after the brief were waived for the trials.
- These screens come from **version 2** (11 agents). Version 3, with the 12th agent, hasn't had a real run.
- The Arabic text still needs a native reviewer.

## ▶️ Try it

Click through the design (Python only):

```bash
python -m http.server 8782 --bind 127.0.0.1 --directory trials/trial-2-v2
# then open http://localhost:8782/mockups/client.html
```

Run the checks:

```bash
python -m unittest discover -s tests          # 49 tests
python scripts/validate_agents.py .claude     # 12 agents, 13 skills
```

Run the agency (needs Claude Code): `claude --agent discovery-interviewer`

## 🗺️ Repo map

```
.claude/agents/    12 roles
.claude/skills/    13 playbooks
scripts/           design linter, flow-test runner, agent validator
tests/             tests for the checks
trials/            two full runs and their comparison
taste-deck/        A/B pairs a client picks from to show their taste
docs/              department manual and agent-writing standard
```

## 👤 Author

**Marwan Aly** · [LinkedIn](https://www.linkedin.com/in/marwan-aly-b5a26b21a) · [GitHub](https://github.com/marwanahmedaly)
Directed the agency's design and trials, building with Claude Code. Sister project: [Agentic Software Agency](https://github.com/marwanahmedaly/agentic-software-agency).

Licensed under [MIT](LICENSE).
