# Extract Mode — Deep Codebase & Documentation Investigation Protocol

## Table of Contents
1. [Mindset & Anti-Abstraction Rules](#1-mindset--anti-abstraction-rules)
2. [8-Pass Deep Discovery Sweep](#2-8-pass-deep-discovery-sweep)
3. [Extracting Real Behaviors, Mechanics & Tech](#3-extracting-real-behaviors-mechanics--tech)
4. [Mapping Reality to Status (`built` / `wip` / `planned`)](#4-mapping-reality-to-status-built--wip--planned)
5. [Right-Sizing Node Count](#5-right-sizing-node-count)
6. [Pre-Authoring Evidence Checklist](#6-pre-authoring-evidence-checklist)

---

## 1. Mindset & Anti-Abstraction Rules

In Extract Mode, you are an investigative systems architect teaching someone how this codebase **actually runs**—not a summarizer skimming filenames.

- **Never describe a file from its filename alone:** Open the actual route handlers, state stores, pipelines, migrations, and middleware before writing a node.
- **Concrete mechanics over abstract nouns:** Never write *"different paths fetch information"*, *"handles various tasks"*, or *"manages state"*. Name the **actual branches, routes, SQL tables, libraries, protocols, and payload fields** you read in code!
- **Cite verified paths & real snippets:** Every `built` / `wip` node's `tech` must point to real files you opened, and at least 20% of nodes should carry a real `code` snippet (endpoint signature, SQL table/constraint, directory layout, or config rule) taken from the repo.
- **Separate implemented code from plans:** Docs, RFCs, and TODOs are great for `planned` nodes—verify whether live code runs them before marking `built`.

---

## 2. 8-Pass Deep Discovery Sweep

Run targeted passes quickly (read real core files; skip lockfiles, build outputs, and vendor bundles):

### Pass 1 — Repo Topology & Manifests
- List directories 2 levels deep.
- Read package/build manifests (`package.json`, `Package.swift`, `pyproject.toml`, `Cargo.toml`, `go.mod`, `Dockerfile`, `docker-compose.yml`, `vercel.json`, `fly.toml`, `.github/workflows/`) to inventory **every real framework, SDK, database driver, and CLI tool** used (`uses`).

### Pass 2 — Entrypoints & User Surfaces (Top Layers)
- Open the main UI routes/pages/views, CLI entrypoints, browser extensions (`manifest.json` + content/background scripts), or SDK exports.
- Identify **what distinct things a user can do inside each surface** (these become `behaviors`!).

### Pass 3 — Core Orchestration, API Routes & Branching Logic (CRITICAL!)
- Open the main API routes, controllers, engines, and orchestrators.
- Trace **every major branch (`if` / `switch` / handler dispatch)** inside hubs:
  - What input triggers each branch?
  - What happens step-by-step (`how`)?
  - Which exact library, helper, or external API does each branch invoke (`uses`)?

### Pass 4 — Data Stores, Migrations & State Stocks
- Read SQL migrations, ORM schemas (`prisma/schema.prisma`, Drizzle, SQLAlchemy, CoreData, Swift SQLite DDL), file-storage conventions, caches, and queues.
- Capture actual table names, constraints, indexes, and RLS/access policies (ideal for `code` snippets and `uses`).
- Separate **Primary Sources of Truth** from **Derived Indexes / Caches** and **Operational State**.

### Pass 5 — Trust Boundaries, Auth & Safety Guards
- Open auth middleware, token/session verifiers, RLS policies, SSRF guards (`safe-fetch`), input validators (`zod`, `pydantic`), encryption modules, and permission prompts.
- Trace what happens when auth fails, input is malformed, or a hostile URL/payload arrives (`failure`).

### Pass 6 — Background Workers, Pipelines & External Integrations
- Open async workers, cron jobs, queues, file watchers (`FSEvents`, chokidar), webhooks, and third-party SDK wrappers (OpenAI/Gemini, Stripe, Resend, S3/R2, OIDC).
- Record exact retry/backoff behavior, timeouts, external tool dependencies (e.g., `ffmpeg`, `yt-dlp`), and graceful fallbacks.

### Pass 7 — Real End-to-End Workflow Traces
- Pick 3–6 core user or background journeys and trace them **file-to-file** across layers, noting both the plain-English story AND the exact technical call chain (`POST /route -> middleware -> SQL query -> event`) for each step.

### Pass 8 — Docs, ADRs & Plans
- Read `README.md`, `CLAUDE.md`/`AGENTS.md`, `docs/decisions*`, and roadmaps to capture **why** choices were made (real `tradeoff` contrasts) and what is `wip` vs `planned`.

---

## 3. Extracting Real Behaviors, Mechanics & Tech

Whenever a component feels "big" (a workspace UI, a multi-format API route, an enrichment pipeline, an auth layer, a database), **never collapse it into one generic sentence**. Break it into:

1. **`how` (3–5 ordered steps):** The primary mechanical path through the component from trigger/input to output/side-effect.
2. **`uses` (2–6 `{ name, role }` entries):** Every concrete library, runtime, protocol, SQL feature, or internal service it relies on and *what exact job it does there*.
3. **`behaviors` (2–4 distinct modes/branches):** Each distinct path inside the component—e.g., for an enrichment pipeline:
   - *Behavior 1: Web article metadata* (trigger: URL saved → safe-fetch HTML → OpenGraph parse → Postgres update; tech: `safe-fetch`, `cheerio/OG parser`, `Postgres`).
   - *Behavior 2: Local media/video thumbnailing* (trigger: media saved → checks local CLI tools → extracts thumbnail → uploads to R2; tech: `ffmpeg`, `Cloudflare R2`).
   - *Behavior 3: Optional AI analysis* (trigger: enrichment enabled → sends clean text to Gemini → stores summary/tags; tech: `Gemini API`, `Postgres`).

---

## 4. Mapping Reality to Status (`built` / `wip` / `planned`)

| Status | Exact Criteria |
|---|---|
| `built` | Implemented and wired into the live runtime path (bonus if covered by tests). |
| `wip` | Partial seam, empty table, "Coming Soon" gated route, or half-wired integration in source today. |
| `planned` | Documented in roadmap/RFC/ADR/issues or proposed by user, with no live implementation yet. |

---

## 5. Right-Sizing Node Count

Aim for **14 to 42 nodes** total:
- **Small app / CLI / single service:** 12–20 nodes across 3–5 layers.
- **Medium full-stack or native desktop app:** 20–34 nodes across 5–7 layers.
- **Large platform:** 28–42 nodes at **C4 Container / Subsystem** granularity (put fine-grained sub-paths inside `behaviors` rather than creating 90 tiny boxes!).

---

## 6. Pre-Authoring Evidence Checklist

Before writing `atlas.json`, verify you have concrete file-backed answers for all eight:
- [ ] For every node, do I know **how** it works step-by-step (`how`)—not just what it's named?
- [ ] For every node, do I know **what exact tech/tools** it uses and **what role each plays** (`uses`)?
- [ ] For every Core Hub, have I extracted **2–4 distinct `behaviors`** with triggers, mechanics, and tech?
- [ ] Do at least 20% of nodes include real `code` snippets (routes, SQL tables/constraints, payload shapes, or directory layouts)?
- [ ] Have I traced 3–6 **Workflows** with both plain narration AND real technical call chains per step?
- [ ] Do all **Trust Boundaries** (`local`/`gate`/`ext`) and **Stocks vs Flows** match real runtime reality?
- [ ] Are **Feedback Loops** (`R`/`B`) and **Failure Modes** grounded in actual code behavior (e.g., real fallbacks, missing retries, RLS checks)?
- [ ] Does every `tradeoff` state a concrete contrast (*Chose X over Y*)?
