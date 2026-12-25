# <Project Name> — Respawn Spec

> **Nature:** Complete implementation manifest for the current version.
> Think: requirements checklist for provisioning a server.
> **Purpose:** Disaster rebuilds, migrations, handoffs. Feed to an AI
> or engineer → functionally identical system from zero.
> **Maintenance rule:** Any change to pricing, ledger math, webhook
> events, or schema MUST update the corresponding section same-session.
>
> - Snapshot: commit `<sha>` (<date>)
> - Build: `<command>` → <status>
> - Runtime: <exact versions, e.g. Node 20 / Python 3.12 / Postgres 15>

---

## 0. How to read this

- §1–3: 10-minute overview for decision makers / new owners.
- §4–10: exact reproduction details for engineers.
- §11–12: deployment & disaster runbooks (execute in order).
- §13–14: boundaries & acceptance criteria (check before launch).

---

## 1. System overview & topology

<ASCII diagram. Every component, every arrow, every trust boundary.
Mark what's yours, what's a vendor, and where the money/data flows.>

```
Example:

                    ┌─────────────────────────────────────────┐
                    │  Hosting (frontend + API)                │
                    └──────┬──────────────┬───────────────────┘
                           │              │
                    ┌──────▼──────┐  ┌─────▼──────┐
                    │  Database   │  │  Payments  │
                    │  (vendor)   │  │  (vendor)  │
                    └─────────────┘  └────────────┘
```

## 2. Tech stack

<Exact versions. Not "latest". If it matters, pin it. Include the
package manager and lockfile strategy.>

| Layer | Choice | Version | Notes |
|---|---|---|---|
| Runtime | | | |
| Framework | | | |
| Database | | | |
| Hosting | | | |
| Auth | | | |
| Payments | | | |

## 3. Repo structure

<Directory tree, one-line purpose per directory. A stranger should
know where things live without grepping.>

## 4. Environment variables

| Variable | Purpose | Required | Default |
|---|---|---|---|
| | | | |

**Rules:**
- Names and purpose only. **NEVER values.**
- If a variable's purpose needs more than one sentence, simplify the variable.
- Note which are needed at build time vs runtime.

## 5. Database

### 5.1 Tables

<Table: every column, type, constraints, and WHY it exists.
"Why" is the part everyone skips and the part that matters most.>

### 5.2 Functions / RPCs / migrations

<Signatures, behavior, atomicity guarantees. Migration order if it matters.>

### 5.3 Idempotency design

<How you prevent double-processing. Key formats, unique constraints,
what happens on retry.>

## 6. Billing lifecycle

<Skip this section only if money never moves through your system.
If it does, this section is load-bearing.>

### 6.1 Products & prices

<Every product, price, billing cycle. Note WHERE each was created
(dashboard click-path or API call) — you'll need to redo it.>

### 6.2 Checkout flows

<The paths money takes in. What creates what, in what order.>

### 6.3 Webhook event map

| Event | System action | Idempotency key |
|---|---|---|
| | | |

### 6.4 Ledger invariants

<The rules money obeys, stated as invariants:
- "X can never go negative"
- "Y is the single source of truth for Z"
- "Refunds never touch W"
If an invariant is ever violated, that's a P0, not a data fix.>

## 7. Auth & anti-abuse

<Every gate: what triggers it, what it checks, what happens on failure.
Thresholds as NUMBERS, not adjectives ("30 days", not "established").
Include rate limits, fraud rules, and the exact error the user sees.>

## 8. API routes

| Route | Method | Auth | Purpose |
|---|---|---|---|
| | | | |

<Complete. If it's not in this table, it doesn't exist.>

## 9. Pages / surfaces

| Route | Purpose | Auth required |
|---|---|---|
| | | |

## 10. Brand assets

<Where files live, naming conventions, approved variants.
Also note what NOT to use — deprecated logos, banned claims,
words that must never appear on the marketing site.>

## 11. Deployment

### 11.1 Build & local run

<Exact commands, in order. What "success" looks like
(exit 0 isn't enough — what output proves it worked?).>

```bash
# example
npm install
npm run build   # must be N/N pages, 0 errors
```

### 11.2 Platform settings

<Build command, output directory, runtime flags, env var wiring.
Document every quirk you discovered the hard way — the next person
should not have to discover it again.>

### 11.3 Launch checklist (IN ORDER)

1. <Numbered. Each step executable by a stranger.>
2. <Include the "boring" steps: DNS, OAuth callback URLs, webhook endpoints.>
3. <End with: run §14.>

## 12. Disaster recovery runbook

> **Assume worst case:** code, database, and all third-party configs are gone.
> Rebuild from this file alone.

**Phase 0 — Prepare** (hours)
- <Gather: this file, password manager, vendor account access.>

**Phase 1 — Data layer**
- <Create database → run schema (§5) → verify tables/functions.>

**Phase 2 — Third parties**
- <Recreate in dependency order: auth app, payments products + webhooks,
  hosting project, DNS. Reference §4, §6, §11.2.>

**Phase 3 — Application**
- <Deploy → set env vars (§4) → smoke test.>

**Phase 4 — Verification**
- <Run the full §14 matrix. Nothing ships until it's green.>

### Isolated rollback drill

1. Use a disposable offline sandbox with synthetic data and stubbed services.
   Abort before making changes if the target is uncertain or can reach production.
2. Record the known-good build ID and the checksum of a read-only database
   fixture. Run the candidate on a copy and insert a marker row to simulate a bad write.
3. Stop writes and restore the known-good build and a fresh copy of the fixture
   together. Restart the sandbox with background jobs paused.
4. Verify the running build ID and restored data checksum against the baseline.
   Confirm the marker is gone, then run §14 against the stubs.
   Abort on any mismatch or failed check. Record the result and discard the sandbox.

## 13. Known limitations & TODOs

<Brutal honesty. What's untested, what's duct-taped, what keeps you up.
Every "we'll fix it later" lives here so "later" actually happens.>

- <Example: "Webhook signature verification never tested end-to-end.">
- <Example: "Table X stores Y in plaintext — encrypt on migration.">

## 14. E2E acceptance matrix

| # | Scenario | Expected |
|---|---|---|
| 1 | <Happy path: signup → pay → core action> | |
| 2 | <Abuse case: duplicate, replay, fraud> | |
| 3 | <Failure case: payment fails, provider down> | |
| … | | |

<Cover: happy paths, abuse cases, failure cases, money cases.
After any rebuild or migration, run top to bottom. Green or it didn't happen.>

---

*End. Last updated: <date>. Snapshot: <version>.*
