## Dev loop (poc)

Light pipeline run by the jyau-life manager. The one shared description of it is `~/Documents/jyau-life/docs/manager-contract.md` (section "The poc flow"); the skills in `.claude/skills/` only point at it and keep what is this repo's own. Issues are the backlog; Jeremy decides WHAT gets built. No PR.
- Checks: the `checks=` command of this repo's block in `scripts/mac-manager/repos.conf` (jyau-life), run in the worktree and again on the base branch after the push.
- Shipped: ONE squashed commit on the base branch (`<what> (Refs #N)`, never `Closes`), this file and the README updated in the same commit.
- A failed check after the push pauses the repo and flags Jeremy; it never reverts.
