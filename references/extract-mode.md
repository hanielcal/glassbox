# Extract Mode — Codebase & Documentation Investigation Protocol

## Table of Contents
1. [Mindset & Anti-Hallucination Rules](#1-mindset--anti-hallucination-rules)
2. [7-Pass Discovery Sweep](#2-7-pass-discovery-sweep)
3. [Mapping Reality to Status (`built` / `wip` / `planned`)](#3-mapping-reality-to-status-built--wip--planned)
4. [Choosing Granularity (Right-Sizing Node Count)](#4-choosing-granularity-right-sizing-node-count)
5. [Pre-Authoring Evidence Checklist](#5-pre-authoring-evidence-checklist)

---

## 1. Mindset & Anti-Hallucination Rules

In Extract Mode, you are an investigative systems architect—**not** a creative writer.

- **Read before naming:** Never invent components because they "usually exist" in a stack (e.g., do not add Redis, Kafka, or an API Gateway unless you verified them in files).
- **Cite real paths:** Every `built` or `wip` node's `tech` field must point to actual directories, files, schemas, or packages you read.
- **Separate code from plans:** Architecture docs, RFCs, TODOs, and roadmaps are gold for `planned` nodes—just verify whether code already implements them before labeling them `built`.
- **Keep scope truthful:** If the user asked to map a specific subsystem (e.g., "the AI layer" or "payments"), anchor the atlas on that subsystem and treat surrounding app layers as boundary nodes.

---

## 2. 7-Pass Discovery Sweep

Run these targeted passes quickly (read only key files; avoid dumping giant lockfiles or minified bundles):

### Pass 1 — Repo Topology & Manifests
- List top-level directories and 2 levels deep.
- Read package/build manifests to establish real languages, frameworks, and runtime dependencies:
  - JS/TS: `package.json`, `pnpm-workspace.yaml`, `turbo.json`, `next.config.*`
  - Apple/Swift: `Package.swift`, `*.xcodeproj` / `Sources/`
  - Python: `pyproject.toml`, `requirements.txt`
  - Rust/Go/JVM: `Cargo.toml`, `go.mod`, `pom.xml`, `build.gradle*`
  - Infra: `Dockerfile`, `docker-compose.yml`, `terraform/`, `fly.toml`, `vercel.json`, `.github/workflows/`

### Pass 2 — Entrypoints & Surfaces (Top Layers)
- Locate user-facing surfaces: web routes/pages, mobile screens, SwiftUI/AppKit views, CLI commands, public REST/GraphQL/MCP endpoints, or SDK surfaces.
- Note what the human (or external client) actually touches first.

### Pass 3 — Core Orchestration & Business Logic
- Trace from an entrypoint down into controllers, routers, state stores, engines, job orchestrators, or domain services.
- Identify the **Core Hubs**—the 25–40% of components with the highest fan-in/fan-out that hold the architecture together.

### Pass 4 — Data Stores, Schemas & State Stocks
- Inspect migrations, SQLite/SQL schemas, ORM models (`prisma/schema.prisma`, Drizzle, SQLAlchemy, CoreData), file storage directories, caches, queues, and local config stores.
- Separate **Sources of Truth** from **Derived Indexes / Caches** and **Operational State**.

### Pass 5 — Trust Boundaries, Auth & Safety Guards
- Search for authentication, authorization, middleware, CORS/CSP, rate limiting, input validation, encryption/Keychain, sandboxing, SSRF checks, or policy engines.
- Identify every exact boundary crossing where data leaves the local process, crosses into a third-party API, or ingests untrusted external input.

### Pass 6 — Background Loops, Ingestion & External World
- Find cron jobs, webhooks, queues/workers, file watchers (`FSEvents`, chokidar), event buses, telemetry, and third-party SDK/HTTP clients.
- Identify real **Feedback Loops** (caching/indexing flywheels, retries, rate-limit backpressure, thermal/cost caps) and **Failure Modes** (try/catch fallbacks, circuit breakers, offline behavior, rebuildable indexes).

### Pass 7 — Docs, ADRs & Plans
- Read `README.md`, `CLAUDE.md`/`AGENTS.md`, `docs/decisions*`, `docs/architecture*`, or roadmap docs to capture **why** choices were made (real trade-offs!) and what is `wip` vs `planned`.

---

## 3. Mapping Reality to Status (`built` / `wip` / `planned`)

| Status | Exact Criteria |
|---|---|
| `built` | Implemented and wired into the live runtime path (bonus if covered by tests). |
| `wip` | Partial seam, empty schema table, feature-flagged code, or only one half of a two-way integration exists in the repo today. |
| `planned` | Documented in roadmap/RFC/ADR/issues or discussed by the user, with no live implementation yet. |

Never inflate `wip` or `planned` into `built`. Honesty is what makes an atlas useful for onboarding and planning.

---

## 4. Choosing Granularity (Right-Sizing Node Count)

Aim for **14 to 42 nodes** total—dense enough to teach the real architecture, clean enough to scan in one sitting:

- **Small app / CLI / single service:** 12–20 nodes across 3–5 layers.
- **Medium full-stack or native desktop app:** 20–34 nodes across 5–7 layers.
- **Large platform / multi-service system:** 28–42 nodes grouped at **C4 Container / major Subsystem** granularity (do not create a node for every single utility file or React button—collapse helpers into their owning subsystem!).

---

## 5. Pre-Authoring Evidence Checklist

Before writing `atlas.json`, verify you can answer all seven from actual files:
- [ ] What are the 2–4 foundational ideas behind this system?
- [ ] Where is the main Trust Boundary (what is inside vs. outside our control)?
- [ ] Which components are true **Stocks** (persistent state) vs. **Flows**?
- [ ] What are 4–6 real **Core Pillars** the codebase actually delivers?
- [ ] What are 3–5 concrete **Workflows** you traced line-by-line through the code?
- [ ] What real **Trade-offs** (*Chose X over Y*) explain why the stack looks the way it does?
- [ ] What actually breaks—and what catches it—in 3–5 realistic **Failure Modes**?
