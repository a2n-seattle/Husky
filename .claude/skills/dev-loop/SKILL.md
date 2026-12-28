---
name: dev-loop
description: Light dev loop for a poc repo. Follows the shared manager contract; this file keeps only what is this repo's own.
---

# dev-loop (poc)

Follow `~/Documents/jyau-life/docs/manager-contract.md`, section "The poc flow" (all behaviours marked poc). This repo's settings are its block in `~/Documents/jyau-life/scripts/mac-manager/repos.conf` (`base`, `checks`, `wt_dir`); the manager name is the repo name.

## What is this repo's own
- Checks: the `checks` command of the block, run in the worktree and again on the base branch after the push.
- Shipping: no PR; ONE squashed commit on the base branch, `<what> (Refs #N)`, this repo's README and CLAUDE.md updated in it.
- A failed check after the push pauses the repo (the contract says how) and never reverts.
- Guardrails: no secrets, deploy files or workflows; nothing destructive on data; paid calls only as a dry run (those issues are `needs-human`).
