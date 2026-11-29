# Plan Mode — Greenfield Architecture Discovery Protocol

## Table of Contents
1. [When Plan Mode Applies](#1-when-plan-mode-applies)
2. [Adaptive Discovery Interview](#2-adaptive-discovery-interview)
3. [Making a Planned Atlas Concrete & Buildable](#3-making-a-planned-atlas-concrete--buildable)
4. [Handling Open Decisions & Phased Status](#4-handling-open-decisions--phased-status)
5. [Stop Rule Before Generating](#5-stop-rule-before-generating)

---

## 1. When Plan Mode Applies

Use Plan Mode when the user wants to **design a software system before writing code**—mapping its layers, tech stack, data ownership, concrete behaviors, relationships, workflows, and safeguards so they can study, critique, and refine the architecture early.

A great planned System Atlas is **specific enough to build from**: it names concrete technologies, step-by-step mechanics, data shapes, real trade-offs, and honest failure modes—never vague placeholders like *"Backend service handles business logic."*

---

## 2. Adaptive Discovery Interview

**Never re-ask what the user already stated.** Read their prompt carefully and ask only the missing high-leverage questions (4–6 concise grouped questions in one turn):

1. **Purpose & Surfaces:** Who uses this, on which surfaces (web, native desktop, mobile, CLI, browser extension, API), and what is the single core job it must nail?
2. **Core Pillars (What makes it different):** What 3–5 non-negotiable promises define the product? (e.g., local-first speed, zero-knowledge privacy, multiplayer sync, $0 hosting cost).
3. **Top Workflows & Key Behaviors:** What are the 2–4 most important end-to-end journeys, and what distinct modes or capture/input types must the core components support?
4. **Data Ownership & Trust Boundaries:** Where does user data live (local device, single-tenant cloud, multi-tenant SaaS)? What sensitive data or third-party APIs/LLMs cross boundaries?
5. **Stack & Constraints (NFRs):** Preferred languages/frameworks (or open to recommendation?), team size (solo vs. team), budget/hosting ceiling, offline needs, or scale targets?

If the user asks you to *"propose a complete v1 architecture for X right away"*, skip the interview, state your explicit assumptions in `meta.footnote` and `intro`, and compile a rich, concrete v1 System Atlas they can react to and iterate on.

---

## 3. Making a Planned Atlas Concrete & Buildable

Every node in Plan Mode must still meet the full Glassbox v2 explanatory standard—planning is when step-by-step mechanics and tech choices matter MOST:

- **Right-size complexity:** Do not propose Kubernetes, Kafka, and 12 microservices for a solo-builder v1 unless scale/compliance genuinely demands it. Prefer modular monoliths, SQLite/PostgreSQL, and clean seams—and explain *why* in `tradeoff` (*Chose X over Y*).
- **Spell out `how` & `uses` concretely:** For every planned component, write the exact 3–5 step execution flow (`how`) and name the exact recommended technologies + why each was picked (`uses`, e.g., `SQLite WAL -> atomic <5 ms local writes`, `Zod -> runtime payload validation`).
- **Break Core Hubs into `behaviors`:** Show the distinct modes each major subsystem must handle (e.g., *Create*, *Sync/Conflict Merge*, *Offline Queue*; or *Free Tier* vs *Paid Tier*) along with the tech for each behavior.
- **Include concrete `code` shapes:** Put planned API endpoints, SQL schema sketches, or folder layouts in `code` on key hubs so the plan doubles as a technical spec!
- **Design for failure from Day 1:** Every external dependency (LLM API, payment rail, auth provider, network link) needs an honest `failure` scenario and explicit `guard` fallbacks.
- **Pair growth with brakes:** Pair every Reinforcing growth loop (`R`) with a Balancing safety, cost, rate-limit, or thermal loop (`B`).

---

## 4. Handling Open Decisions & Phased Status

Customize `meta.statusLabels` in Plan Mode so build phases read clearly:
- `built`: Existing systems/services already in place that this app integrates with (e.g., `"Existing"`).
- `wip`: MVP / Phase 1 core scope to build first (e.g., `"MVP (Phase 1)"`).
- `planned`: Post-MVP / Phase 2+ roadmap scope (e.g., `"Phase 2+"`).

---

## 5. Stop Rule Before Generating

If the user is still undecided on a **foundational fork** that changes half the diagram (for example: *local-first native app vs. cloud web app*, or *self-hosted vs. managed SaaS*), present the 2–3 concrete options with trade-offs and let the user pick **before** compiling `atlas.json`.
