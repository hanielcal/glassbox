# Glassbox Canonical Schema (`atlas.json`)

## Table of Contents
1. [Top-Level Structure](#1-top-level-structure)
2. [Meta & Overview Intro](#2-meta--overview-intro)
3. [Families & Apple Tint Slots](#3-families--apple-tint-slots)
4. [Trust Zones & Numbered Bands](#4-trust-zones--numbered-bands)
5. [Nodes (Dual-Audience Spec)](#5-nodes-dual-audience-spec)
6. [Edges (Directed Relationships)](#6-edges-directed-relationships)
7. [Core Pillars & Workflows](#7-core-pillars--workflows)
8. [Systems Lens (Trust, Stocks, Loops, Failures)](#8-systems-lens-trust-stocks-loops-failures)
9. [Writing Rubric (Plain vs. Technical)](#9-writing-rubric-plain-vs-technical)

---

## 1. Top-Level Structure

Every Glassbox System Atlas is compiled from one UTF-8 JSON file with these top-level keys:

```json
{
  "meta": { "...": "title, subtitle, footnote, status labels" },
  "intro": { "...": "eyebrow, heading, ideas[], how[]" },
  "families": [ "...2 to 7 domain tint definitions..." ],
  "zones": [ "...1 to 3 trust-boundary zones containing bands..." ],
  "nodes": { "<node_id>": { "...component spec..." } },
  "edges": [ ["from_id", "to_id", "Plain description", "Short protocol tag"] ],
  "pillars": [ "...4 to 6 Core Pillars..." ],
  "workflows": [ "...3 to 6 step-by-step Workflows..." ],
  "loops": [ "...2 to 6 Reinforcing/Balancing Feedback Loops..." ],
  "failures": [ "...2 to 6 Failure Mode scenarios..." ]
}
```

---

## 2. Meta & Overview Intro

```json
"meta": {
  "title": "Acme Payments Architecture",
  "subtitle": "How checkout requests move from the browser through idempotent ledgers to bank rails. Click any card to trace upstream inputs and downstream calls.",
  "footnote": "Extracted from acme-payments on main (commit abc1234). Built = live in production; Partial = behind feature flag; Planned = RFC approved.",
  "statusLabels": {
    "built": "Built & working",
    "wip": "Partial / in progress",
    "planned": "Planned"
  }
},
"intro": {
  "eyebrow": "System Overview",
  "heading": "Three ideas behind Acme Payments",
  "ideas": [
    {
      "lead": "1. Every charge is idempotent by key.",
      "body": "Network retries never double-charge a customer because every write checks a unique client key inside PostgreSQL."
    },
    {
      "lead": "2. Append-only ledger as source of truth.",
      "body": "Balances are derived from immutable journal entries so finance audits reconcile to the cent."
    }
  ]
}
```

- `meta.statusLabels` is optional (defaults to `Built & working`, `Partial / in progress`, `Planned`).
- `intro.ideas` should contain 2–4 crisp, memorable core mental models of the system.

---

## 3. Families & Apple Tint Slots

Define 2 to 7 domain families matching **this specific project**. Each family chooses one of the 7 built-in Apple-minimal tint slots:

| `tint` value | Visual Role | Best Used For |
|---|---|---|
| `neutral` | Crisp white / neutral dark surface | User interfaces, apps, surfaces, CLI touchpoints |
| `blue` | Whisper ice-blue wash | Core logic, orchestration, API gateways, routing, brains |
| `green` | Whisper sage wash | Databases, filesystems, caches, state stocks, memory |
| `amber` | Whisper warm sand wash | Ingestion, pipelines, queues, capture, workers, async jobs |
| `violet` | Whisper iris wash | Agents, integrations, plugins, IPC bridges, ML/AI runtimes |
| `rose` | Whisper blush wash | Security, auth, policy engines, billing, compliance gates |
| `external` | Dashed muted stone surface | Third-party APIs, cloud vendors, browsers, outside world |

```json
"families": [
  { "id": "ui", "label": "Surfaces", "tint": "neutral" },
  { "id": "core", "label": "Core Engine", "tint": "blue" },
  { "id": "data", "label": "Data & State", "tint": "green" },
  { "id": "workers", "label": "Pipelines", "tint": "amber" },
  { "id": "external", "label": "External APIs", "tint": "external" }
]
```

---

## 4. Trust Zones & Numbered Bands

`zones` group layers inside clear architectural perimeters. A subtle dashed trust-boundary divider renders automatically between zones (customize the divider text with `barrierLabel` on the zone that follows it).

```json
"zones": [
  {
    "id": "inside",
    "title": "Inside Your Infrastructure · Private VPC",
    "sub": "Controlled runtime — authenticated traffic only",
    "external": false,
    "bands": [
      {
        "num": "01",
        "title": "Client Surfaces",
        "sub": "Web, mobile & admin UI",
        "cols": 4,
        "nodes": ["web_app", "mobile_app", "admin_ui"]
      }
    ]
  },
  {
    "id": "third_party",
    "barrierLabel": "Trust Boundary · Leaves Private Network (HTTPS / Webhooks)",
    "title": "External Services · Third-Party Vendors",
    "sub": "Outside our process & SLA control",
    "external": true,
    "bands": [
      {
        "num": "05",
        "title": "External World",
        "sub": "Payment rails, auth & email",
        "cols": 3,
        "nodes": ["stripe_api", "auth0", "resend"]
      }
    ]
  }
]
```

- Every node ID in `nodes` must appear in **exactly one** band (no unplaced orphans, no duplicates).
- `cols` should be `2`, `3`, or `4` (match the band's node count so rows look balanced).

---

## 5. Nodes (Dual-Audience Spec)

Keys of `nodes` are short lowercase snake_case IDs (`[a-z0-9_-]+`).

```json
"ledger_db": {
  "name": "Ledger PostgreSQL",
  "tag": "Append-only double-entry financial source of truth",
  "fam": "data",
  "role": "Primary Stock (SOT)",
  "hub": true,
  "status": "built",
  "tb": "local",
  "sf": "stock",
  "what": [
    "Stores every debit and credit as an immutable row rather than overwriting a balance number.",
    "Enforces idempotency keys via a unique index so retried network requests never create duplicate charges."
  ],
  "why": "Every cent is auditable and crash-safe even when mobile clients or payment webhooks retry.",
  "pattern": "Append-Only Double-Entry Ledger with Unique Idempotency Keys",
  "tradeoff": "Chose strict serializable PostgreSQL writes over NoSQL horizontal sharding to guarantee zero balance drift.",
  "failure": "If primary fails, synchronous standby promotes automatically (<15s) while API returns retryable 503.",
  "tech": "db/migrations/004_ledger.sql, src/ledger/writer.ts (PostgreSQL 16).",
  "code": "UNIQUE (merchant_id, idempotency_key)",
  "chips": ["post_entry", "get_balance", "reconcile_day"]
}
```

Required fields on every node:
- `name` (short card title, <= 34 chars preferred)
- `tag` (1-line plain tagline visible on the card, <= 82 chars preferred)
- `fam` (must match an `id` in `families`)
- `role` (2–3 word architectural role shown in inspector, e.g. `Orchestrator`, `Primary Stock`, `Policy Gate`)
- `hub` (`true` for the ~25–40% load-bearing Core Hubs; `false` for supporting components)
- `status` (`"built"` | `"wip"` | `"planned"`)
- `tb` (Trust Boundary class: `"local"` safe internal | `"gate"` enforced policy/auth checkpoint | `"ext"` external/untrusted)
- `sf` (Systems Thinking class: `"stock"` persistent accumulation/store/budget | `"flow"` active process/UI/pipeline)
- `what` (array of 1–3 concise plain-English paragraphs)
- `why` (1–2 sentences explaining human/business/user value)
- `pattern` (named system design pattern)
- `tradeoff` (explicit *Chose X over Y because...*)
- `failure` (what breaks here and what mitigates/catches it)
- `tech` (verified file paths, runtime, libraries, or planned module paths)

Optional fields:
- `code` (short monospace snippet, schema, directory tree, or priority rule)
- `chips` (array of short monospace tags—e.g. tool names, endpoints, queue topics, or sub-services)

---

## 6. Edges (Directed Relationships)

Each edge is a 4-element tuple `[from_id, to_id, plain_description, short_protocol_tag]`:

```json
["checkout_api", "ledger_db", "Writes idempotent debit/credit entries", "SQL TX"]
```

- **Direction matters!** `from_id -> to_id` represents the primary direction of invocation or data flow. Selecting `ledger_db` renders `checkout_api` as **Upstream (`← in`, indigo)**; selecting `checkout_api` renders `ledger_db` as **Downstream (`out →`, blue)**.
- Keep `short_protocol_tag` compact (<= 16 chars, e.g., `HTTPS SSE`, `gRPC`, `SQLite <10ms`, `FSEvents`, `Kafka`, `Unix 0600`) because it appears directly on wire labels.

---

## 7. Core Pillars & Workflows

```json
"pillars": [
  {
    "title": "Zero double charges",
    "nodes": ["checkout_ui", "checkout_api", "ledger_db", "webhook_worker"],
    "blurb": "Every retry—whether from flaky mobile networks or duplicate Stripe webhooks—hits the same unique key check."
  }
],
"workflows": [
  {
    "title": "Customer pays for an order",
    "steps": [
      ["checkout_ui", "Customer taps Pay; browser generates a UUID idempotency key and submits checkout."],
      ["checkout_api", "API validates the session, checks rate limits, and creates a pending ledger intent."],
      ["stripe_api", "Gateway authorizes the card and returns a signed confirmation."],
      ["ledger_db", "Immutable debit/credit entries commit atomically inside PostgreSQL."]
    ]
  }
]
```

- `pillars`: 3–6 items, each referencing at least 2 valid node IDs.
- `workflows`: 3–6 items, each with 3–10 `[node_id, narration]` steps.

---

## 8. Systems Lens (Trust, Stocks, Loops, Failures)

Optional `lensNotes` lets you customize the summary callouts inside the **Trust Boundaries** and **Stocks & Flows** inspector panels for *this specific system*:

```json
"lensNotes": {
  "trust": {
    "local": "Services running inside our private VPC with zero public ingress.",
    "gate": "Auth middleware, WAF, webhook HMAC verifier, and payment egress client.",
    "ext": "Customer browsers, Stripe API, and external bank rails."
  },
  "stocks": {
    "summary": "• Ledger PostgreSQL (immutable financial Source of Truth).\n• Redis Idempotency Cache (fast deduplication stock).\n• Dead-Letter Queue (unprocessed webhook events waiting for retry)."
  }
},
"loops": [
  {
    "code": "B1",
    "kind": "B",
    "title": "Backpressure & Rate-Limit Brake",
    "type": "Balancing Loop (Stability)",
    "nodes": ["api_gateway", "redis_cache", "checkout_api"],
    "edges": [["api_gateway", "redis_cache"], ["redis_cache", "checkout_api"]],
    "plain": "When traffic spikes abnormally, token-bucket counters throttle excess requests before the database saturates.",
    "design": "Stock: token bucket + DB connection pool. Delay: milliseconds. Leverage point: rejecting excess load at the edge protects healthy checkouts."
  }
],
"failures": [
  {
    "id": "stripe_down",
    "title": "Payment Provider Outage",
    "down": ["stripe_api", "checkout_api"],
    "guard": ["webhook_worker", "ledger_db", "checkout_ui"],
    "plain": "Stripe stops responding. Pending intents time out cleanly without corrupting balances, and UI shows a clear retry state.",
    "design": "Circuit breaker trips after 5 consecutive timeouts; pending intents never commit until signed webhook reconciliation succeeds."
  }
]
```

- `loops`: `kind` must be `"R"` (Reinforcing) or `"B"` (Balancing); `code` is `R1`, `R2`, `B1`, etc.
- `failures`: `down` lists impacted/paused nodes; `guard` lists safeguards/fallbacks that contain blast radius or keep working.

---

## 9. Writing Rubric (Plain vs. Technical)

| Field | Good (Clear, Specific) | Bad (Vague AI Slop) |
|---|---|---|
| `tag` | `"Packs quote, notes & history inside exact model token budget"` | `"Handles context management and optimization"` |
| `why` | `"Stops long books from crashing the chat and cites your own notes automatically."` | `"Improves user experience and system performance."` |
| `tradeoff` | `"Chose SQLite FTS5 + vDSP over Qdrant/Pinecone to avoid background daemons on 16 GB laptops."` | `"Balances scalability and simplicity."` |
| `failure` | `"If SQLite corrupts, delete it—Indexer rebuilds 100% from ~/Documents/Notes/."` | `"Handles errors gracefully with fallbacks."` |
| `tech` | `"Model/MemoryDatabase.swift, Model/KnowledgeSearch.swift (SQLite FTS5 BM25)"` | `"Backend database module"` |
