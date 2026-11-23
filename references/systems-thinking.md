# Systems Design & Systems Thinking Reference

## Table of Contents
1. [Why Combine C4, arc42, and Systems Thinking](#1-why-combine-c4-arc42-and-systems-thinking)
2. [C4 Hierarchy in a Layered Atlas](#2-c4-hierarchy-in-a-layered-atlas)
3. [arc42 Quality Attributes & Trade-offs (ADRs)](#3-arc42-quality-attributes--trade-offs-adrs)
4. [Trust Boundaries (Security Architecture)](#4-trust-boundaries-security-architecture)
5. [Stocks & Flows (Donella Meadows)](#5-stocks--flows-donella-meadows)
6. [Feedback Loops: Reinforcing (R) & Balancing (B)](#6-feedback-loops-reinforcing-r--balancing-b)
7. [Failure Modes & Blast Radius Containment](#7-failure-modes--blast-radius-containment)

---

## 1. Why Combine C4, arc42, and Systems Thinking

Static architecture diagrams only capture **anatomy** (which boxes exist). Real software is a living socio-technical system with **physiology** (how data moves, where state piles up, what spirals out of control, and what happens under failure).

Glassbox fuses three battle-tested frameworks into one unified model:
- **C4 Model (Simon Brown):** Zoomable hierarchy from System Context → Core Containers/Hubs → Components → Code paths.
- **arc42:** Explicit documentation of quality goals (NFRs), architectural trade-offs (ADRs), runtime workflows, and cross-cutting constraints.
- **Systems Thinking (Donella Meadows):** Stocks, flows, delays, reinforcing/balancing feedback loops, boundaries, and leverage points.

---

## 2. C4 Hierarchy in a Layered Atlas

Reflect hierarchy through **three simultaneous cues** in `atlas.json`:
1. **Top-to-bottom vertical flow (`bands`):** Place human/client touchpoints in Layer `01`, core orchestration/logic in the middle, durable state & background pipelines beneath, and external services in a separate dashed **External Zone** at the bottom.
2. **Core Hubs vs. Supporting Components (`hub: true` vs `false`):**
   - Mark **25–40% of nodes** as `hub: true`: the C4 Container-level load-bearing pieces (main UI shell, API gateway/router, core orchestrator, primary database, egress policy gateway, main external API).
   - Mark supporting modules, secondary screens, helper indexes, and optional lanes as `hub: false`.
   - Test your choices mentally: if the user clicks **`Core Hubs`**, do the remaining cards still tell the complete high-level architectural story?
3. **Code pointers (`tech`):** Ground every component in C4 Level-4 reality by naming actual source files, modules, schemas, or packages.

---

## 3. arc42 Quality Attributes & Trade-offs (ADRs)

Architecture is defined by **what you choose to optimize and what you deliberately give up** (Non-Functional Requirements / NFRs: latency, privacy, offline resilience, cost, simplicity, consistency, maintainability).

- Every node's `tradeoff` must follow the **ADR contrast form**:
  > *"Chose [Decision A] over [Alternative B] to gain [Quality X], accepting [Constraint Y]."*
- Bad: *"Uses PostgreSQL for reliable storage."*
- Good: *"Chose single-node PostgreSQL with strict transactions over distributed NoSQL to guarantee financial consistency, accepting vertical scaling limits up to ~10k writes/sec."*

---

## 4. Trust Boundaries (Security Architecture)

A **Trust Boundary** is any perimeter where data, identity, or execution crosses between domains with different privilege or trust levels (e.g., public internet → backend API, browser DOM → native app, untrusted webpage text → AI agent with write tools, tenant A → tenant B).

Tag every node accurately with `tb`:
- `"local"`: Runs strictly inside the trusted core perimeter (no direct untrusted ingress or external egress).
- `"gate"`: **Policy Enforcement Point (PEP)** sitting right on a boundary—authentication middleware, rate limiter, input sanitizer, privacy policy filter, single egress proxy, HMAC verifier, human approval card, or UID-verified IPC socket.
- `"ext"`: Lives outside the system's process or trust control (third-party SaaS APIs, cloud LLM endpoints, public internet, external user CLIs, untrusted webhooks).

**Diagnostic check:** If an `"ext"` node connects directly to a sensitive `"local"` stock with no `"gate"` between them, call that out honestly in `failure`!

---

## 5. Stocks & Flows (Donella Meadows)

- **Stock (`sf: "stock"`):** An accumulation of information, state, or capacity that persists and can be measured at a snapshot in time.
  - Examples: databases, plain-file vaults, object storage buckets, search/vector indexes, Redis caches, message/dead-letter queues, user preference weights, monthly API credit/quota budgets.
  - Always distinguish **Primary Source-of-Truth Stocks** (irreplaceable data) from **Derived / Rebuildable Stocks** (indexes, caches, materialized views).
- **Flow (`sf: "flow"`):** Processes, surfaces, routers, workers, APIs, and sensors that read from, write into, or transform stocks over time.

**Why it reveals architecture quality:**
- Healthy decoupling: if a Flow halts (network drop, worker crash), Stocks remain intact and consistent.
- Hidden decay: if an unfiltered Inflow writes low-signal garbage into a Stock, downstream quality silently degrades over weeks.

---

## 6. Feedback Loops: Reinforcing (R) & Balancing (B)

Include **2–6 real closed causal loops** in `loops`—never fake ones:

- **Reinforcing Loops (`kind: "R"`):** Amplify change in the same direction (flywheels or vicious spirals).
  - Examples: *Capture → richer index → better answers → more capture*; *User ratings → preference weights → sharper recommendations*; *Cache hits → lower DB load → faster responses*.
- **Balancing Loops (`kind: "B"`):** Seek a limit or equilibrium like a thermostat.
  - Examples: *Rate limiting & backpressure*; *Token budgeting & cost meters*; *Privacy policy & human approval gates*; *Thermal/battery throttling*; *Dead-letter queue + exponential backoff*; *Automated CI/CD test gates blocking regressions*.

For each loop's `design` field, explicitly name:
1. **Stock** being regulated or compounded,
2. **Delay** (milliseconds, daily batch, weeks), and
3. **Leverage point** (the single rule or threshold that keeps the loop healthy).

---

## 7. Failure Modes & Blast Radius Containment

Include **3–5 realistic failure scenarios** in `failures` covering the system's biggest real-world hazards:
- Network / external API outage (offline mode or third-party 5xx)
- Storage / derived index corruption or lock contention
- Quota / rate-limit / traffic spike exhaustion
- Adversarial input (prompt injection, spoofed webhook, SSRF, unauthorized tenant access)
- Runaway background job / worker / agent loop

For every scenario:
- `down`: exact node IDs that pause, error, or degrade (the **blast radius**).
- `guard`: exact node IDs that detect, block, fall back, or continue operating cleanly (**safeguards**).
- If a system genuinely lacks a safeguard for an important failure mode (especially in Extract Mode or early Plan Mode), state that honestly in `plain` and `design`—truth beats false reassurance.
