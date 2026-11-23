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
  layers, trust boundaries, core pillars, workflows, stocks & flows, feedback
  loops, trade-offs, and failure modes). Do not use for quick inline Mermaid
  snippets, single-class UML charts, or small single-function flowcharts.
license: MIT
metadata:
  author: Haniel Cal
  homepage: https://hanielcal.com
  category: system-atlas
  version: "1.0.0"
---

# Glassbox — System Atlas Builder

Turn any opaque software system—existing or planned—into a transparent **System Atlas**: a calm, self-contained HTML artifact that anyone can click through in plain English while giving engineers real architectural rigor (C4 hierarchy, arc42 trade-offs, trust boundaries, stocks & flows, feedback loops, and failure modes).

**Core engineering split:**
- **High freedom (your job):** Investigate the real codebase or guide the user's architectural planning, apply genuine systems thinking, and author a complete, accurate `atlas.json`.
- **Low freedom (deterministic scripts):** Never hand-write or fork the 900+ lines of HTML/CSS/SVG/JS from scratch. Always validate your JSON with [scripts/validate_map.py](./scripts/validate_map.py) and compile the final HTML with [scripts/build_map.py](./scripts/build_map.py).

---

## Stage 0 — Detect Mode First

Decide which entry path fits the user's request before gathering details:

1. **Extract Mode (Existing System / Repo / Docs):**
   - Trigger: The workspace contains source code, configs, or architecture docs, and the user wants to understand, document, or study how it works.
   - Load [references/extract-mode.md](./references/extract-mode.md) and gather verified evidence from files before proposing nodes.
2. **Plan Mode (Greenfield / Unbuilt Idea):**
   - Trigger: No codebase exists yet, or the user is designing a new product, rewrite, or major subsystem from scratch.
   - Load [references/plan-mode.md](./references/plan-mode.md) and run a focused discovery interview (skipping anything the user already answered) before drafting the blueprint.
3. **Hybrid / Update Mode (Evolving System):**
   - Trigger: A codebase exists *plus* a roadmap/plan, or an existing `atlas.json` needs updating.
   - Combine Extract Mode for `built` / `wip` components with Plan Mode for `planned` components—every node carries an honest status (`built`, `wip`, or `planned`).

If the intent is genuinely ambiguous (e.g., an empty workspace with a vague prompt), ask one concise question clarifying whether we are **planning from scratch** or **mapping an existing repo/folder**.

---

## Workflow (5 Steps)

### Step 1 — Gather Deep Evidence or Planning Inputs
- Follow [references/extract-mode.md](./references/extract-mode.md) (for repos/docs) or [references/plan-mode.md](./references/plan-mode.md) (for greenfield planning).
- **Evidence rule:** In Extract Mode, never guess stack choices, protocols, or file paths—read actual manifests, entrypoints, schemas, security guards, and docs. If a planned feature is only in a doc/issue, mark it `planned`, never `built`.
- **Completeness rule:** Gather enough substance to populate *every* layer cleanly: trust boundaries, durable state stores, key user/background workflows, real trade-offs, and realistic failure scenarios.

### Step 2 — Apply Systems Design & Systems Thinking
- Load [references/systems-thinking.md](./references/systems-thinking.md).
- Map the system across four complementary lenses so the atlas is structurally and dynamically honest:
  1. **Layered Hierarchy & Trust Zones:** Top-to-bottom layers (`01` human touchpoints → orchestration → capabilities → persistent state → ingestion/background loops → external boundary). Mark the load-bearing **Core Hubs** (`hub: true`, typically 25–40% of nodes) so the `Core Hubs` zoom shows the C4 skeleton cleanly.
  2. **Core Pillars (4–6):** The non-negotiable architectural bets that define the product, tied to the exact components that deliver them.
  3. **Workflows (3–6):** Step-by-step end-to-end stories (5–9 steps each) showing real actions crossing layers.
  4. **Systems Lens:**
     - **Trust Boundaries** (`local` safe internal / `gate` enforced boundary checkpoint / `ext` external or untrusted).
     - **Stocks & Flows** (`stock` persistent accumulation vs `flow` active pipeline/processor).
     - **Feedback Loops (3–5):** Real Reinforcing (`R`) and Balancing (`B`) loops with stock, delay, and leverage points.
     - **Failure Modes (3–5):** Concrete breakdown scenarios separating blast radius (`down`) from automatic safeguards/fallbacks (`guard`).

### Step 3 — Author `atlas.json`
- Load [references/schema.md](./references/schema.md) and write the canonical JSON file (e.g., `docs/system-atlas.json` or a path the user requests).
- Write **every node** for two audiences without diluting either:
  - **Plain (`what`, `why`, `tag`):** Zero-jargon everyday language—what it does and why a human cares.
  - **Technical (`pattern`, `tradeoff`, `failure`, `tech`, optional `code` / `chips`):** Named system-design pattern, explicit *Chose X over Y* trade-off, failure behavior, and verified file paths or planned modules.
- Map the system's domains cleanly onto the 7 built-in Apple-minimal tint slots (`neutral`, `blue`, `green`, `amber`, `violet`, `rose`, `external`). Never invent custom neon hex colors.

### Step 4 — Validate Deterministically (Mandatory Gate)
Run the validator script bundled with this skill (using the path to this skill directory):

```bash
python3 <skill_dir>/scripts/validate_map.py <path/to/atlas.json>
```

- Fix **all errors** (broken edge IDs, unplaced or duplicate nodes, missing plain/technical fields, invalid tint slots, empty workflows/loops/failures, missing Core Hubs) before compiling.
- Review any warnings (e.g., isolated nodes with zero edges, too few hubs, missing feedback loops) and resolve them unless genuinely intentional.

### Step 5 — Compile & Verify the Standalone HTML
Compile the validated JSON into a single zero-dependency offline HTML System Atlas:

```bash
python3 <skill_dir>/scripts/build_map.py <path/to/atlas.json> -o <path/to/system-atlas.html>
```

- Confirm the command exits `0` and reports node, edge, pillar, workflow, loop, and failure counts matching your JSON.
- If the environment has browser preview or artifact rendering, open or surface the generated `.html` file so the user can immediately click through it.
- Keep `atlas.json` alongside the HTML (or offer to save it) so future updates only require editing JSON and re-running `build_map.py`.

---

## Stop Rules & Quality Guardrails

1. **Never hand-author the HTML template.** Always use `scripts/build_map.py` with `templates/atlas-shell.html` so layout, Apple-minimal styling, dark/light themes, SVG wire routing, accessibility, and the Concept Guide stay bug-free and consistent.
2. **Never fabricate architecture.** In Extract Mode, mark unverified or aspirational items `planned` or omit them; cite real file paths. In Plan Mode, explicitly label assumptions and trade-offs.
3. **Never write vague filler.** Avoid empty phrases like *"handles logic"* or *"ensures scalability"*. Every `tradeoff` must name what was traded away (*"Chose X over Y because..."*), and every `failure` must state what actually happens when that part breaks.
4. **Preserve the clean Apple aesthetic.** Do not modify `templates/atlas-shell.html` to add left-border stripes/bevels, neon glows, or external CDN links. Keep the `Made by HC` attribution intact per the MIT License.
5. **Respect user stop points.** In Plan Mode, if major architectural decisions are still open (e.g., local-first vs. cloud SaaS, monolith vs. distributed), pause after the short discovery interview to align before generating the final atlas.
