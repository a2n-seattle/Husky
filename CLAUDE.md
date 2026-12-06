## Dev loop (poc)

Light pipeline run by the jyau-life manager (`docs/poc-template/` there). Issues are the backlog; Jeremy decides WHAT gets built. Stages: filed, triaged, plan proposed, approved, building, verifying, manual testing (only if needed), shipped. No PR.
- Only issues labelled `approved` are built, in the work order the governor gives. Flagged issues (`needs-info`, `needs-human`, `blocked`, `hold`, `epic`) are never built.
- Building: a worktree `<wt_dir>/issue-<N>` on a local branch `issue-<N>` (work-in-progress commits allowed there only). Verifying: the repo's quick checks (`checks=` in its block of `scripts/mac-manager/repos.conf` in jyau-life) in the worktree.
- Manual testing, if the issue needs a human try: `needs-manual-test`, Jeremy confirms. NOTHING is committed to the base branch until the change is verified and manually tested.
- Shipped: the branch is squashed into ONE commit on the base branch (`git merge --squash`, `<what> (Refs #N)`, never `Closes`, this file and the README updated in the same commit), pushed, the checks run again, the issue is closed with what changed and how it was verified.
- A failed check after the push never auto-reverts: the repo is paused (`dev-governor.mjs pause --manager <name>`), the issue gets `needs-human` with the failing check, the last good commit and `git revert <sha>`.
- `needs-human`, never built by the loop: secrets, deploy files, `.github/workflows/`, destructive data, and anything that spends real money or paid API calls without a dry run.
