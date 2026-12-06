---
name: issue-create
description: Turn a chunk of text (an idea or a bug) into a GitHub issue on this repo, extending an overlapping open issue instead of duplicating it.
---

# issue-create

1. `gh issue list --state open --json number,title` and look for a close overlap. Overlap: add a comment to that issue instead and say so.
2. Otherwise `gh issue create` with a short title and a body: what and why, what done looks like. Add the label `bug` or `idea`.
3. Reply with the issue link. Do not build it: only Jeremy's `approved` label (or a comment that is only `approved`) lets the dev-loop build.
