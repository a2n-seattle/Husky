---
name: dev-loop
description: Light dev loop for a poc repo. Stages: filed, triaged, plan proposed, approved, building, verifying, manual testing (only if needed), shipped. No PR. Nothing reaches the base branch until it is verified and, if needed, manually tested; then ONE squashed commit.
---

# dev-loop (poc)

Settings come from this repo's block in `~/Documents/jyau-life/scripts/mac-manager/repos.conf` (`base`, `checks`, `wt_dir`); the manager name is the repo name.

1. Gate: `node ~/Documents/jyau-life/scripts/dev-governor.mjs check --manager <name>`. Not ok: stop and say why.
2. Pick the next one: `node ~/Documents/jyau-life/scripts/dev-governor.mjs next --manager <name>` (the work order and priority) and take its `build` issue; it must carry `approved` and no `needs-info`, `needs-human`, `blocked`, `hold`, `epic`. None: stop (do not poll). NEVER build without `approved`; a plan comment ("Plan v<k>", one line is enough) is proposed first and approved by Jeremy.
3. Building: worktree `<wt_dir>/issue-<N>` on a LOCAL branch `issue-<N>` from `origin/<base>`. Work-in-progress commits are fine there; they never reach `<base>` as they are. Stay inside the plan; update README/CLAUDE.md as needed.
4. Verifying: run the `checks` command from repos.conf in the worktree. Red: back to building, nothing leaves the branch.
(While the checks run, put the label `verifying` on the issue and remove it when they pass or fail: the Dev board shows the Verifying chamber from it.)
5. Manual testing, only if the issue needs a human try: comment what to try, label `needs-manual-test`, wait for Jeremy ("tested"). Nothing is committed to `<base>` meanwhile.
6. Shipping, only now: record `git rev-parse origin/<base>` (last good commit), `git checkout <base>`, `git merge --squash issue-<N>`, ONE commit `<what> (Refs #N)` (never `Closes`) with the repo docs updated in it, `git push origin <base>`, run `checks` again on `<base>`, remove the worktree and branch.
7. Failed check after the push: `node ~/Documents/jyau-life/scripts/dev-governor.mjs pause --manager <name> "<failing check>"`, label `needs-human`, comment the failing check, the last good commit and `git revert <sha>`. Never auto-revert.
8. Close: comment what changed and how it was verified, then `gh issue close <N>`.

Guardrails: no secrets, deploy files or workflows; nothing destructive on data; anything that spends real money or paid calls runs only as a dry run. Those issues are `needs-human`.
