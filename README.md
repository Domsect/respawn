# respawn

**Respawn is a one-file checkpoint for your entire system — when everything dies, you come back whole.**

**Git is not a full backup plan.** This is the other half.

A Respawn file is a single markdown document from which a competent engineer — or a competent AI — can rebuild your entire project from zero. Code, database, third-party configs, billing rules, auth policies, deployment steps. Everything git doesn't version.

## The problem

Your repo versions your code. It does not version:

- Everything **outside** the repo (payment dashboards, OAuth app configs, hosting build settings, DNS, env vars and the order they go in)
- **Decisions** (why the billing ledger works that way, why policy X exists)
- **Sequence** (the ordered procedure for rebuilding — not a pile of facts)
- **Business constraints** (pricing freezes, legal red lines, policies that look arbitrary until you learn the painful story behind them)

The gap between "the code" and "the thing that actually runs" is the **reconstruction gap**. For most solo founders and small teams, it's measured in weeks. You just don't notice until something explodes.

## What's here

| File | Purpose |
|---|---|
| [`RESPAWN_TEMPLATE.md`](RESPAWN_TEMPLATE.md) | The copy-paste skeleton. 14 sections, zero fluff. Fill it in, maintain it. |
| [`README.md`](README.md) | You're reading it. |

## How to use it

1. Copy `RESPAWN_TEMPLATE.md` into your project (e.g. as `docs/ENGINEERING_SPEC.md`).
2. Fill in every section. Be specific enough that a stranger could execute §12 without calling you.
3. **Maintain it like code.** Any change to pricing, ledger math, webhook events, or schema updates the spec *in the same session*. A stale spec is worse than none — it's confidently wrong instructions during a crisis.
4. **Set your respawn point.** Every time the system reaches a stable state, freeze a versioned copy (`RESPAWN_1.0.0.md`, `1.0.1.md`, …). Keep old ones. That's your time machine.

### The maintenance trick

Documentation rots because updating it costs more than skipping it. Fix the economics:

- **Live copy** in the repo, updated same-session with code changes.
- **Versioned snapshots** outside the repo on every stable milestone.
- **Automate it if you can.** Standing rule with your AI assistant ("regenerate the snapshot every time we stabilize"), or a CI check that fails when a new env var appears without a spec entry. The update must be cheaper than skipping it.

## The acceptance test

> Hand this file — and nothing else — to a competent engineer who has never seen your project. Could they rebuild it?

Not "understand it." *Rebuild it.* Every "they'd have to ask me about…" is a bug in your spec.

## What this is not

- **Not a backup.** It tells you *how* to rebuild; it doesn't contain your data. Back up your database like an adult.
- **Not a wiki.** Wikis are where runbooks go to die. One file, versioned, maintained.
- **Not for weekend projects.** If you can rebuild it from memory in an afternoon, you don't need this.

## Background

This template grew out of a simple 3 AM thought experiment: *if everything vanished tonight — code, database, vendor configs — how long would the rebuild take?* The full write-up: [Git Is Not a Full Backup Plan](#) *(link your post here)*.

## License

MIT. Steal it, adapt it, don't credit me. Just maintain the file.
