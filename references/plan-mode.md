# Plan Mode — Greenfield Architecture Discovery Protocol

## Table of Contents
1. [When Plan Mode Applies](#1-when-plan-mode-applies)
2. [Adaptive Discovery Interview](#2-adaptive-discovery-interview)
3. [Designing Honest Trade-offs & Boundaries](#3-designing-honest-trade-offs--boundaries)
4. [Handling Open Decisions & Status](#4-handling-open-decisions--status)
5. [Stop Rule Before Generating](#5-stop-rule-before-generating)

---

## 1. When Plan Mode Applies

Use Plan Mode when the user wants to **design a software system before writing code**—planning its layers, tech stack, data ownership, concepts, relationships, workflows, and safeguards so they can study the whole picture and refine decisions early.

A great planned System Atlas is **opinionated, concrete, and falsifiable**: it names real patterns, real trade-offs, and real failure modes instead of vague boxes labeled "Backend" and "Database".

---

## 2. Adaptive Discovery Interview

**Never ask questions the user already answered.** Read their prompt carefully, infer sensible defaults where low-risk, and ask **only the missing high-leverage questions** (ideally 4–6 compact, grouped questions in a single turn):

1. **Purpose & Core Users:** Who uses this, on what device/surface (web, mobile, native desktop, CLI, API), and what is the single core job it must nail?
2. **Core Pillars (What makes it different):** What 3–5 non-negotiable promises define the product? (e.g., local-first ownership, real-time multiplayer, sub-100ms speed, zero vendor lock-in, strict privacy).
3. **Top Workflows:** What are the 2–4 most important end-to-end journeys a user (or background job) runs?
4. **Data, Ownership & Trust Boundaries:** Where does user data live (local device, single-tenant cloud, multi-tenant SaaS)? What sensitive data or external third-party APIs/LLMs cross boundaries?
5. **Constraints & Stack Preferences (NFRs):** Preferred languages/frameworks (or open to recommendation?), team size (solo founder vs. team), budget/hosting limits, offline needs, or scale targets?

If the user explicitly says *"just propose a complete architecture for X and let me react to it"*, skip the interview, state your explicit assumptions in `meta.footnote` and `intro`, and compile a rich v1 System Atlas they can critique and iterate on.

---

## 3. Designing Honest Trade-offs & Boundaries

When proposing architecture in Plan Mode, proactively think through what builders usually forget until it hurts:

- **Right-size the complexity:** Do not propose Kubernetes, Kafka, and 12 microservices for a solo-builder v1 unless scale/compliance genuinely demands it. Prefer modular monoliths, SQLite/PostgreSQL, and clear seams that can evolve later—and explain that choice explicitly in `tradeoff`.
- **Place explicit Trust Boundaries:** Separate client/untrusted input, authentication/policy gates, internal execution, persistent storage, and third-party APIs. Never assume client validation or LLM prompts are security boundaries.
- **Design for failure from Day 1:** Every external dependency (payment provider, LLM API, email service, network link) needs an honest `failure` scenario in the atlas: *What degrades? What fallback or queue catches it?*
- **Identify Stocks & Feedback Loops early:** Spot where data or cost accumulates (storage growth, API spend, queue backlogs, noisy user-generated data) and pair every Reinforcing growth loop (`R`) with a Balancing safety/cost/rate-limit loop (`B`).

---

## 4. Handling Open Decisions & Status

In Plan Mode, use the 3 status values meaningfully to show decision maturity:
- `built`: Existing systems/tools already in place that the new system plugs into (e.g., an existing Stripe account, existing database, or installed CLI).
- `wip`: Architectural decisions already locked/prototyped or Phase 1 MVP scope (customize `meta.statusLabels` if helpful, e.g., `"built": "Existing"`, `"wip": "MVP (Phase 1)"`, `"planned": "Phase 2+"`!).
- `planned`: Full target architecture components not yet built.

Using `meta.statusLabels` to label phases (e.g., `Existing` / `MVP (v1)` / `Later (v2+)`) makes Plan Mode maps dramatically clearer for roadmapping!

---

## 5. Stop Rule Before Generating

If the user is still unsure on a **foundational fork** that changes half the diagram (for example: *local-first desktop app vs. hosted web SaaS*, or *BYO-key vs. hosted proxy*), present the 2–3 concrete options with their trade-offs and let the user choose **before** compiling `atlas.json`. Once the core shape is aligned, compile the complete System Atlas in one clean pass.
