# Glassbox

**Turn any software system—planned or already built—into a calm, interactive System Atlas.**

Glassbox is an open, cross-agent AI skill (compliant with the [agentskills.io](https://agentskills.io) standard) that investigates an existing codebase or guides you through planning a new system, then compiles a single, zero-dependency, offline-ready HTML **System Atlas**.

Most architecture diagrams fail one of two audiences: static boxes overwhelm non-technical founders and collaborators, while high-level slides hide the trade-offs, boundaries, and failure modes engineers actually need. Glassbox bridges both in one Apple-minimal interactive file.

---

## What a Glassbox System Atlas Includes

- **Layered Visual Hierarchy:** Groups components inside explicit trust-boundary zones (e.g., on-device vs. cloud, client vs. backend vs. external services), numbered layers, and subtle Core Hub vs. component weight (`All` / `Core Hubs` zoom).
- **Model-Independent Explanatory Depth (v2 Hard Gates):** Every component explains **What it does**, **Why it matters**, **How it works step by step**, **Distinct Behaviors & Modes** (with trigger, mechanics, and per-behavior tech), and **Powered by** (concrete libraries, APIs, and protocols + the exact role each plays). `scripts/validate_map.py` deterministically blocks abstract one-line summaries so quality never depends on which AI model runs the skill.
- **Directional Click-Through Tracing:** Clicking any component dims unrelated layers, separates **Upstream inputs** (indigo) from **Downstream calls** (blue), draws protocol wire labels (with a native Apple toggle), spotlights specific wires on hover, and builds a clickable navigation path.
- **Core Pillars:** The 4–6 non-negotiable architectural bets that define the product, highlighting the exact components built to deliver each promise.
- **Workflows:** Step-by-step interactive walkthroughs (with Next/Back/Play and keyboard arrows) pairing plain narration with the exact technical call chain (`route -> check -> query`) at every step.
- **Systems Lens (C4 + arc42 + Donella Meadows):**
  - **Trust Boundaries:** Separates safe internal components, enforced policy gates, and external/untrusted services.
  - **Stocks & Flows:** Distinguishes durable state accumulations (files, databases, caches, budgets) from active pipelines.
  - **Feedback Loops:** Maps Reinforcing (`R`) flywheels/spirals and Balancing (`B`) safety/cost/thermal thermostats.
  - **Failure Modes:** Interactive stress-tests showing blast radius (*Impacted*) alongside automatic *Safeguards & Fallbacks*.
- **Dual-Audience Reading Levels (`Plain` · `Both` · `Technical`):** Plain walkthroughs up front; behaviors, Powered-by tech, patterns, trade-offs (*Chose X over Y*), failure safeguards, and real source paths/code underneath—plus a built-in **Concept Guide** explaining every framework term in plain English.
- **Zero Dependencies & Offline-Ready:** Compiles to one self-contained `.html` file (no CDN, no server, light & dark themes) using pure Python 3 standard library scripts.

---

## Installation

Glassbox works across **Claude Code**, **Antigravity**, **Cursor**, **Codex**, **Gemini CLI**, and any agent supporting `SKILL.md`.

### Recommended (Shared Global Install on macOS / Linux)

Clone `glassbox` into `~/.agents/skills/glassbox`, then symlink it to the agents you use:

```bash
# 1. Clone into the open standard global directory
mkdir -p ~/.agents/skills
git clone https://github.com/hanielcal/glassbox.git ~/.agents/skills/glassbox

# 2. Link for Claude Code
mkdir -p ~/.claude/skills
ln -sfn ~/.agents/skills/glassbox ~/.claude/skills/glassbox

# 3. Link for Antigravity
mkdir -p ~/.gemini/config/skills
ln -sfn ~/.agents/skills/glassbox ~/.gemini/config/skills/glassbox
```

### Project-Local Install (Inside One Repository)

Copy the `glassbox/` folder into `.agents/skills/glassbox/` (Antigravity / open standard) or `.claude/skills/glassbox/` (Claude Code).

### Requirements

- **Python 3.8+** (standard library only — zero `pip install` needed).

---

## How to Use It

Just talk to your AI agent naturally in either mode:

- **Study an existing codebase (Extract Mode):**
  > *"Use Glassbox to build a System Atlas of this repository so I can study how every layer connects."*
- **Plan new software before coding (Plan Mode):**
  > *"Use Glassbox to help me plan the architecture, tech stack, and trade-offs for [my app idea] as a System Atlas."*
- **Document an evolving roadmap (Hybrid Mode):**
  > *"Update our System Atlas with what's built vs. partial vs. planned for v2."*

---

## Skill Package Layout

```text
glassbox/
├── SKILL.md                   # Entrypoint, trigger routing, mode selection, execution pipeline
├── README.md                  # Documentation & cross-agent install guide
├── LICENSE                    # MIT License (Copyright © 2026 Haniel Cal)
├── references/
│   ├── schema.md              # Canonical atlas.json schema & plain/technical writing rubric
│   ├── extract-mode.md        # Evidence-backed codebase investigation protocol
│   ├── plan-mode.md           # Greenfield architecture discovery interview
│   └── systems-thinking.md    # C4, arc42 ADRs, Stocks & Flows, Loops, Boundaries & Failure Modes
├── templates/
│   └── atlas-shell.html       # Self-contained Apple-minimal interactive System Atlas engine
├── scripts/
│   ├── validate_map.py        # Deterministic schema, graph integrity & quality validator
│   └── build_map.py           # Deterministic atlas.json -> standalone .html compiler
├── examples/
│   └── northstar-notes-atlas.html  # Compiled interactive example System Atlas
└── evals/
    ├── scenarios.md           # Trigger & output evaluation scenarios
    └── fixtures/
        └── sample-app.atlas.json
```

---

## Creator

Created by **Haniel Cal** — [hanielcal.com](https://hanielcal.com) · [Substack](https://substack.com/@hanielcal) · [Instagram](https://www.instagram.com/haniel.cal/)

Licensed under the [MIT License](./LICENSE).
