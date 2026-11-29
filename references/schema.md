# Glassbox v2 Canonical Schema (`atlas.json`)

## Table of Contents
1. [Top-Level Structure](#1-top-level-structure)
2. [Meta & Overview Intro](#2-meta--overview-intro)
3. [Families & Apple Tint Slots](#3-families--apple-tint-slots)
4. [Trust Zones & Numbered Bands](#4-trust-zones--numbered-bands)
5. [Nodes (What + Why + How + Uses + Behaviors + Tech)](#5-nodes-what--why--how--uses--behaviors--tech)
6. [Edges (Directed Relationships)](#6-edges-directed-relationships)
7. [Core Pillars & Rich 3-Part Workflows](#7-core-pillars--rich-3-part-workflows)
8. [Systems Lens (Trust, Stocks, Loops, Failures)](#8-systems-lens-trust-stocks-loops-failures)
9. [Anti-Abstraction Writing Rubric (Bad vs. Good)](#9-anti-abstraction-writing-rubric-bad-vs-good)

---

## 1. Top-Level Structure

Every Glassbox System Atlas compiles from one UTF-8 JSON file with these top-level keys:

```json
{
  "meta": { "...": "title, subtitle, footnote, statusLabels" },
  "intro": { "...": "eyebrow, heading, ideas[]" },
  "families": [ "...2 to 7 domain tint definitions..." ],
  "zones": [ "...1 to 3 trust-boundary zones with numbered bands..." ],
  "nodes": { "<node_id>": { "...full component spec..." } },
  "edges": [ ["from_id", "to_id", "Concrete description", "Short protocol tag"] ],
  "pillars": [ "...4 to 6 Core Pillars..." ],
  "workflows": [ "...3 to 6 Workflows with [node_id, plain_narration, tech_mechanism]..." ],
  "loops": [ "...2 to 6 Reinforcing/Balancing Feedback Loops..." ],
  "failures": [ "...2 to 6 Failure Mode scenarios..." ]
}
```

---

## 2. Meta & Overview Intro

```json
"meta": {
  "title": "Acme Payments",
  "subtitle": "How checkout requests travel from the browser through idempotent ledgers to bank rails. Click any card to trace inputs, outputs, and behaviors.",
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
      "body": "Balances are derived from immutable journal entries so finance audits reconcile to the exact cent."
    }
  ]
}
```

- Avoid ending `meta.title` with `"— System Atlas"` if you don't want it in the heading; `build_map.py` handles page `<title>` cleanly without duplicating `"System Atlas"`.

---

## 3. Families & Apple Tint Slots

Define 2 to 7 domain families matching **this specific project**, each using one of the 7 built-in Apple-minimal tint slots:

| `tint` | Visual Role | Best Used For |
|---|---|---|
| `neutral` | Crisp white / neutral dark surface | User interfaces, apps, surfaces, CLI touchpoints |
| `blue` | Whisper ice-blue wash | Core logic, orchestration, API routers, brains |
| `green` | Whisper sage wash | Databases, filesystems, caches, state stocks, memory |
| `amber` | Whisper warm sand wash | Ingestion, pipelines, queues, capture, async workers |
| `violet` | Whisper iris wash | Agents, integrations, plugins, IPC bridges, ML/AI runtimes |
| `rose` | Whisper blush wash | Security, auth, policy gates, billing, compliance |
| `external` | Dashed muted stone surface | Third-party APIs, cloud vendors, outside world |

---

## 4. Trust Zones & Numbered Bands

Every zone and band MUST carry a meaningful non-empty `sub` explaining that perimeter or layer in plain words.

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
        "sub": "Where customers pay and staff inspect orders",
        "cols": 3,
        "nodes": ["checkout_ui", "merchant_dash", "admin_ui"]
      }
    ]
  },
  {
    "id": "third_party",
    "barrierLabel": "Trust Boundary · Leaves Private Network (HTTPS / Signed Webhooks)",
    "title": "External Services · Third-Party Vendors",
    "sub": "Outside our process and SLA control",
    "external": true,
    "bands": [
      {
        "num": "05",
        "title": "External World",
        "sub": "Payment rails, auth, and transactional mail",
        "cols": 3,
        "nodes": ["stripe_api", "auth0", "resend"]
      }
    ]
  }
]
```

- Every node ID in `nodes` must appear in **exactly one** band (zero orphans, zero duplicates).

---

## 5. Nodes (What + Why + How + Uses + Behaviors + Tech)

Keys of `nodes` are short lowercase snake_case IDs (`[a-z0-9][a-z0-9_-]*`).

```json
"save_endpoint": {
  "name": "Save Intake API",
  "tag": "Validates captures, stores media in R2, and saves owned items to Postgres",
  "fam": "core",
  "role": "Ingestion Boundary",
  "hub": true,
  "status": "built",
  "tb": "gate",
  "sf": "flow",
  "what": [
    "Acts as the single HTTP intake door for browser extension saves, mobile shares, and quick-capture forms. Every incoming quote, webpage link, or image lands here first so nothing writes straight to storage without an owner.",
    "Validates who sent the request, normalizes messy webpage payloads into one clean item schema, routes raw images to object storage, and hands the saved record to the background enrichment pipeline."
  ],
  "why": "Without one validated intake door, every client would duplicate auth checks, write inconsistent schemas, and leave orphan media blobs whenever a save fails halfway.",
  "how": [
    "Receives an authenticated POST /api/extension/save request carrying capture kind, source URL, selection text, or binary attachment.",
    "Verifies the session token via Supabase Auth and confirms the caller holds active write membership for the target vault.",
    "Validates payload shape with Zod; if binary media is present, streams it to Cloudflare R2 and captures the content-addressed storage key.",
    "Inserts the normalized item row into PostgreSQL inside one transaction and fires an async enrichment job without making the browser wait."
  ],
  "uses": [
    { "name": "Next.js Route Handler", "role": "Handles HTTP POST intake, request parsing, and JSON status responses" },
    { "name": "Supabase Auth + RLS", "role": "Resolves caller identity and enforces per-vault write membership" },
    { "name": "Zod", "role": "Validates and normalizes capture payloads before any database write" },
    { "name": "Cloudflare R2", "role": "Stores binary image/media uploads so Postgres stays fast and lean" }
  ],
  "behaviors": [
    {
      "title": "Saving a highlighted web passage",
      "trigger": "User selects text on a webpage and clicks Save in the extension",
      "how": "Validates quote text, page title, and source URL -> inserts an owned quote item in Postgres with its citation anchor -> returns 201 immediately.",
      "tech": ["Next.js Route Handler", "Zod", "PostgreSQL"]
    },
    {
      "title": "Saving an image or media cutout",
      "trigger": "User clips an image or uploads binary media",
      "how": "Checks file size and MIME type -> streams bytes to Cloudflare R2 under a unique object key -> commits the Postgres item row referencing that R2 key.",
      "tech": ["Cloudflare R2", "S3 PutObject", "PostgreSQL"]
    },
    {
      "title": "Saving a bookmark for enrichment",
      "trigger": "User saves a raw URL (article, YouTube video, or social post)",
      "how": "Persists the raw URL immediately so the user sees instant confirmation -> dispatches a background job to Capture Processing to fetch OpenGraph artwork and metadata.",
      "tech": ["PostgreSQL", "Background Pipeline"]
    }
  ],
  "pattern": "Authenticated Command Handler with Out-of-Band Enrichment",
  "tradeoff": "Chose one unified intake route with typed payload branches over separate endpoints per media type to keep auth and rate limits in one place, accepting stricter request-size and timeout discipline.",
  "failure": "Rejected or expired tokens return HTTP 401 before touching storage; if R2 upload succeeds but Postgres write fails, an orphan-cleanup pass reclaims unreferenced blobs.",
  "tech": "src/app/api/extension/save/route.ts, src/lib/membership.server.ts, src/lib/r2.server.ts",
  "code": "POST /api/extension/save\n{ kind: 'quote'|'image'|'link', vaultId, url, text?, mediaKey? }\n-> 201 { itemId, enrichmentQueued: true }",
  "chips": ["POST /api/extension/save", "quote", "image", "link"]
}
```

### Mandatory Node Fields & Hard Validator Gates

| Field | Required | Minimum Quality Gate (enforced by `validate_map.py`) |
|---|---|---|
| `name`, `tag`, `fam`, `role`, `hub`, `status`, `tb`, `sf` | Yes | Valid IDs/enums; `tag` concrete & specific |
| `what` | Yes | **2+ paragraphs** AND **>= 35 words** total (plain English, zero jargon) |
| `why` | Yes | **>= 12 words** explaining real user/engineering consequence |
| `how` | Yes | **2–6 ordered steps**, each **>= 7 words** (`input -> processing -> output`) |
| `uses` | Yes | **2–6 `{ name, role }` items**, each `role` **>= 5 words** |
| `behaviors` | Required on all **Core Hubs (`hub: true`)**; optional on leaf nodes | **2–4 distinct behaviors**; each needs `title`, `trigger` (>=4 words), `how` (>=12 words), and `tech` (non-empty list of strings) |
| `pattern` | Yes | Named system-design pattern |
| `tradeoff` | Yes | **>= 16 words** AND explicit contrast (*Chose X over Y / instead of / rather than / trading / at the cost of / but...*) |
| `failure` | Yes | **>= 12 words** naming what fails *and* how the system contains or handles it |
| `tech` | Yes | Verified file paths, packages, or planned module paths |
| `code` | Optional per node; **required on >= 20% of nodes (min 2)** | Real schema, API payload, SQL constraint, directory tree, or priority rule |
| `chips` | Optional | Short monospace sub-endpoints, tools, or event names |

---

## 6. Edges (Directed Relationships)

Each edge is a 4-element tuple `[from_id, to_id, concrete_description, short_protocol_tag]`:

```json
["save_endpoint", "postgres_db", "Inserts normalized owned item rows inside a transaction", "SQL TX"]
```

- `from_id -> to_id` sets directional coloring (**Upstream `← in` indigo** vs **Downstream `out →` blue**).
- Keep `short_protocol_tag` compact (<= 18 chars) because it renders directly on wire labels.

---

## 7. Core Pillars & Rich 3-Part Workflows

### Core Pillars (`pillars`, 3–6 items)
Each `blurb` must be **>= 18 words** explaining *both* the user promise *and* how the linked components concretely deliver it:

```json
{
  "title": "Capture with full source context",
  "nodes": ["web_ext", "save_endpoint", "postgres_db", "enrichment_pipeline"],
  "blurb": "Every saved highlight, image, or link keeps its original URL, citation anchor, and local media copy so references stay traceable even if the source site changes or goes offline."
}
```

### Workflows (`workflows`, 3–6 items, 3–10 steps each)
Every workflow step is a **3-element tuple**:
`[node_id, plain_narration (>=12 words), technical_mechanism (>=5 words)]`

```json
{
  "title": "Save a web passage from the browser",
  "steps": [
    [
      "web_ext",
      "You highlight a paragraph on an article and click Save in the extension popup, bundling the exact quote with the page title and URL.",
      "content-script.ts reads window.getSelection() + location.href -> sends runtime message to popup"
    ],
    [
      "save_endpoint",
      "The intake API confirms your session belongs to an active vault member, validates the quote payload, and commits the owned record.",
      "POST /api/extension/save -> verifyMembership() -> Zod parse -> INSERT INTO items"
    ]
  ]
}
```

- In `Plain` reading level, readers see the concrete plain narration.
- In `Both` and `Technical` reading levels, readers also see the **Under the hood (this step)** technical mechanism box!

---

## 8. Systems Lens (Trust, Stocks, Loops, Failures)

- `lensNotes.trust`: customized summary text for `local`, `gate`, and `ext` inside this system.
- `lensNotes.stocks.summary`: bulleted summary of the system's primary persistent stocks.
- `loops` (2–6 items): `kind` (`"R"` or `"B"`), `code` (`"R1"`, `"B1"`), `title`, `type`, `nodes[]`, `edges[]`, `plain` (**>= 16 words**), `design` (**>= 16 words**, explicitly naming **Stock**, **Delay**, and **Leverage point**).
- `failures` (2–6 items): `id`, `title`, `down[]`, `guard[]`, `plain` (**>= 14 words**), `design` (**>= 14 words**).

---

## 9. Anti-Abstraction Writing Rubric (Bad vs. Good)

This contrast table shows the exact difference between an **unhelpful abstract summary** (rejected by Glassbox v2) and a **concrete teaching-grade explanation**:

| Dimension | Bad (Abstract / Useless) | Good (Concrete / Teaching-Grade) |
|---|---|---|
| `what` | `"Different paths fetch source information, artwork or optional analysis."` (10 words) | `"Runs background enrichment right after a save lands so raw URLs turn into recognizable cards with titles, cover artwork, and optional AI summaries. Splits work by capture type: webpages go through safe-fetch OpenGraph parsing, videos extract thumbnails locally, and long articles can call Gemini for structured takeaways."` |
| `why` | `"A save has a destination and an owner."` (8 words) | `"Without one validated intake door, every client would duplicate auth checks and leave unowned rows or orphan media files whenever a request drops halfway."` |
| `how` | *(omitted)* | `["1. Pulls newly inserted item...", "2. Checks URL against SSRF blocklist...", "3. Extracts OpenGraph title + cover image...", "4. Writes enriched metadata back to Postgres..."]` |
| `uses` | *(only bare path `src/lib/pipeline.server.ts`)* | `[{ name: "safe-fetch", role: "Blocks localhost/private IP SSRF while fetching public HTML" }, { name: "Gemini API", role: "Generates optional summaries and topic tags for saved essays" }]` |
| `workflow step` | `["db", "Store the owned item."]` | `["db", "PostgreSQL writes the new item inside a transaction guarded by Row-Level Security so only your vault can read or edit it.", "INSERT INTO items (vault_id, owner_id, kind, url, body) -> RLS vault_member_write policy"]` |
| `pillar blurb` | `"A saved passage retains its origin."` | `"Every highlight stores its exact quote text, source URL, and media snapshot in your vault so ideas stay traceable even if the original site disappears."` |
