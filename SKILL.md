---
name: glassbox
description: >-
  Build an interactive, Apple-minimal System Atlas (single offline HTML file)
  for any software system—either by extracting real architecture from an
  existing codebase/docs or by planning a brand-new application before coding.
  Use when the user mentions "glassbox", "system atlas", "architecture map",
  "map how this app/repo works", "visualize my system architecture", "help me
  plan the architecture and tech stack", or wants an interactive system-design
  diagram understandable by both non-technical readers and engineers (covering
  layers, trust boundaries, core pillars, step-by-step mechanics, distinct
  behaviors, underlying tech, workflows, stocks & flows, feedback loops,
  trade-offs, and failure modes). Do not use for quick inline Mermaid snippets,
  single-class UML charts, or small single-function flowcharts.
license: MIT
metadata:
  author: Haniel Cal
  homepage: https://hanielcal.com
  category: system-atlas
  version: "2.0.0"
---

# Glassbox — System Atlas Builder

Turn any opaque software system—existing or planned—into a transparent **System Atlas**: a calm, self-contained HTML artifact that explains **what each part does, why it matters, how it actually works step-by-step, what distinct behaviors it runs, and what concrete tech makes each behavior happen**.

**Core engineering split (model-independent quality):**
- **High freedom (your job):** Investigate the actual implementation (not just filenames) or run a concrete planning discovery, then author a rich, concrete `atlas.json`.
- **Low freedom (deterministic guardrails):** Never hand-write the HTML template and never ship abstract one-line summaries. `scripts/validate_map.py` enforces **both** graph integrity **and** explanatory depth (minimum detail, step-by-step `how`, structured `uses`, per-behavior breakdowns on hubs, concrete trade-offs, and technical workflow steps). If validation fails, deepen your research and fix `atlas.json` until it passes cleanly.

---

## Stage 0 — Detect Mode First

Choose the entry path before gathering details:

1. **Extract Mode (Existing System / Repo / Docs):**
   - Trigger: The workspace contains source code, configs, or architecture docs, and the user wants to understand, study, or document how it works.
   - Load [references/extract-mode.md](./references/extract-mode.md) and **open real implementation files** (routes, stores, pipelines, schemas, auth middleware) before proposing nodes.
2. **Plan Mode (Greenfield / Unbuilt Idea):**
   - Trigger: No codebase exists yet, or the user is designing a new product, rewrite, or major subsystem from scratch.
   - Load [references/plan-mode.md](./references/plan-mode.md) and run an adaptive discovery interview (skipping anything already answered) before drafting the blueprint.
3. **Hybrid / Update Mode (Evolving System):**
   - Trigger: A codebase exists *plus* a roadmap/plan, or an existing `atlas.json` needs updating.
   - Combine Extract Mode for `built` / `wip` components with Plan Mode for `planned` components—every node carries an honest status (`built`, `wip`, or `planned`).

If intent is genuinely ambiguous, ask one concise question clarifying whether we are **planning from scratch** or **mapping an existing repo/folder**.

---

## Workflow (5 Steps)

### Step 1 — Gather Deep Behavioral Evidence (or Planning Decisions)
- Follow [references/extract-mode.md](./references/extract-mode.md) or [references/plan-mode.md](./references/plan-mode.md).
- **No-skimming rule (Extract Mode):** Never summarize a file from its name alone. Open key handlers, engines, schemas, and workers to trace **exact branches, inputs, outputs, libraries, tables, and failure paths**.
- **Multi-behavior rule:** Whenever a component handles multiple modes, input types, or jobs (e.g., saving text vs. saving images vs. saving links; auth for readers vs. writers; local disk vs. R2 storage), capture **each distinct behavior separately** with its own trigger, step-by-step flow, and tech stack.

### Step 2 — Apply Systems Design & Systems Thinking
- Load [references/systems-thinking.md](./references/systems-thinking.md).
- Model the system across four complementary lenses:
  1. **Layered Hierarchy & Trust Zones:** Top-to-bottom numbered layers (`01` human touchpoints → orchestration → capabilities → durable state → background pipelines → external boundary). Mark the load-bearing **Core Hubs** (`hub: true`, 25–40% of nodes).
  2. **Core Pillars (4–6):** Non-negotiable architectural promises tied to the exact components delivering them (explain *how*, not 6-word slogans).
  3. **Workflows (3–6):** Step-by-step end-to-end flows (4–9 steps each). Every step MUST include **both** concrete plain narration (`>=12` words) **and** the exact technical mechanism (`route -> check -> table/event`) executing at that step.
  4. **Systems Lens:**
     - **Trust Boundaries** (`local` safe internal / `gate` enforced checkpoint / `ext` external/untrusted).
     - **Stocks & Flows** (`stock` persistent accumulation vs `flow` active pipeline/UI).
     - **Feedback Loops (3–5):** Real Reinforcing (`R`) and Balancing (`B`) loops specifying stock, delay, and leverage point.
     - **Failure Modes (3–5):** Concrete breakdown scenarios separating blast radius (`down`) from automatic safeguards (`guard`).

### Step 3 — Author Concrete, Teaching-Grade `atlas.json`
- Load [references/schema.md](./references/schema.md) and write the canonical JSON file (e.g., `docs/system-atlas.json`).
- **Mandatory depth on every node** (enforced by `validate_map.py`):
  - `what`: 2+ concrete plain-English paragraphs (`>=35` words total) explaining what it is and what happens inside it.
  - `why`: Concrete human/engineering problem solved (`>=12` words; never a tautology).
  - `how`: 2–6 ordered mechanical steps (`input -> processing -> output`) showing *how* it actually operates.
  - `uses`: 2–6 `{ "name", "role" }` entries listing every real technology, library, API, protocol, or internal mechanism it relies on and *what job each performs*.
  - `behaviors`: **Required on every Core Hub** (2–4 distinct behaviors, each with `title`, `trigger`, concrete `how`, and `tech[]`) and recommended on every multi-mode component.
  - `pattern`, `tradeoff` (explicit contrast: *Chose X over Y because...*), `failure` (what breaks + what catches it), `tech` (verified file paths / planned modules), plus real `code` snippets (schemas, routes, payload shapes, trees) on at least 20% of nodes.
- Map domains cleanly onto the 7 built-in Apple-minimal tint slots (`neutral`, `blue`, `green`, `amber`, `violet`, `rose`, `external`).

### Step 4 — Validate Deterministically (Mandatory Hard Gate)
Run the bundled validator script:

```bash
python3 <skill_dir>/scripts/validate_map.py <path/to/atlas.json>
```

- Fix **all errors**—both structural (broken edges, unplaced nodes, empty subtitles) and explanatory depth (shallow `what`, missing `how`/`uses`/`behaviors`, vague trade-offs, short workflow steps, missing `code` snippets).
- Resolve warnings (vague filler phrases like `"different paths"` or `"handles various"`, isolated nodes, too few loops/failures) before compiling.

### Step 5 — Compile & Verify the Standalone HTML
Compile the validated JSON into a single zero-dependency offline HTML System Atlas:

```bash
python3 <skill_dir>/scripts/build_map.py <path/to/atlas.json> -o <path/to/system-atlas.html>
```

- Confirm exit code `0` and verify reported counts match your JSON.
- Surface or open the generated `.html` file so the user can explore it immediately, and keep `atlas.json` alongside it for easy updates.

---

## Stop Rules & Quality Guardrails

1. **Never hand-author the HTML shell.** Always compile via `scripts/build_map.py` using `templates/atlas-shell.html`.
2. **Never ship abstract filler.** A reader who clicks a card should immediately understand *how the component works step by step*, *what specific tech makes each behavior happen*, and *what breaks if it fails*. If a description could fit any generic app, rewrite it with concrete facts from the codebase or plan.
3. **Never fabricate architecture.** In Extract Mode, verify every file path, table, route, and library in source code; mark unbuilt specs `planned`. In Plan Mode, state explicit assumptions and open forks clearly.
4. **Preserve Apple-minimal design & attribution.** Do not add left-border bevels, neon accents, or external CDN links to `templates/atlas-shell.html`, and keep the `Made by HC` attribution intact per the MIT License.
5. **Pause on major Plan Mode forks.** If foundational architecture choices are still open (e.g., local-first vs. hosted SaaS), align with the user after discovery before generating the final atlas.
