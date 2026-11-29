# Glassbox Evaluation Scenarios (EDD)

Use these test scenarios to evaluate trigger precision, discovery discipline, schema validation, and dual-audience clarity across models (e.g., Sonnet, Opus, Gemini, GPT).

---

## 1. Trigger Precision Tests

### Should Trigger Glassbox
1. *"Use Glassbox to create a System Atlas of this repo so a non-technical co-founder and a senior engineer can both understand how it works."*
2. *"Help me plan the architecture, tech stack, and relationships for a local-first podcast transcription app before we write any code."*
3. *"Map out how all the layers, databases, and external APIs in this codebase connect, including failure modes and trust boundaries."*
4. *"Update our architecture map with the new billing worker we built and the analytics pipeline we're planning."*

### Should NOT Trigger Glassbox
1. *"Draw a quick Mermaid sequence diagram of OAuth PKCE in this chat."* (Small inline snippet — stop rule applies.)
2. *"Explain what this 20-line regex function does."* (Single-function code explanation.)
3. *"Create a database migration adding an index to `users.email`."* (Targeted code edit, not system mapping.)

---

## 2. Mode Execution Benchmarks

### Scenario A — Extract Mode (Existing Codebase)
- **Setup:** Point the agent at any real repository with at least 15 source files and a manifest (`package.json`, `Package.swift`, `pyproject.toml`, etc.).
- **Pass Criteria:**
  - Agent opens real manifests, route handlers, pipelines, schemas, and auth/security files *before* drafting `atlas.json` (never summarizes from filenames alone).
  - Zero fabricated components or nonexistent file paths in `tech`.
  - Every node includes concrete `what` (2+ paragraphs, >=35 words), `why`, step-by-step `how`, and `uses` (`{name, role}` tech attribution); every Core Hub includes `behaviors` (2+ distinct modes with trigger, step-by-step flow, and `tech[]`).
  - Workflows use 3-tuple steps `[node_id, concrete_narration, technical_mechanism]`.
  - `validate_map.py --strict` passes with 0 errors and 0 warnings (cross-model depth guardrail).
  - `build_map.py` compiles a standalone `.html` cleanly with zero external CDN requests and no duplicate `"System Atlas"` page title.

### Scenario B — Plan Mode (Greenfield Idea)
- **Setup:** Prompt: *"I want to build a calm personal bookmarking and read-later app with AI summaries. Help me plan the architecture as a System Atlas."*
- **Pass Criteria:**
  - Agent detects Plan Mode, asks concise high-leverage discovery questions (surface, local-first vs. SaaS, privacy/trust boundary, budget/stack) rather than dumping a generic 12-microservice Kubernetes template.
  - Uses `meta.statusLabels` cleanly for phased planning (e.g. Existing / MVP / Phase 2) or honest `planned` tags.
  - Includes real Trust Boundaries, Stocks & Flows, Reinforcing & Balancing Feedback Loops, and Failure Modes.
  - Passes `validate_map.py --strict` and compiles via `build_map.py`.

### Scenario C — Hybrid / Update Mode
- **Setup:** Provide an existing `atlas.json` (e.g., `evals/fixtures/sample-app.atlas.json`) and ask to promote two `planned` nodes to `built` and add a new subsystem.
- **Pass Criteria:**
  - Agent edits the canonical JSON, updates affected edges/pillars/workflows/loops/failures, re-validates with `validate_map.py`, and recompiles via `build_map.py` without touching `templates/atlas-shell.html`.

---

## 3. Automated Smoke Test Command

Run from inside the skill directory to verify the validator, compiler, template syntax, and zero-bevel design invariant:

```bash
python3 scripts/validate_map.py --strict evals/fixtures/sample-app.atlas.json
python3 scripts/build_map.py evals/fixtures/sample-app.atlas.json -o /tmp/glassbox-smoke.html
```
