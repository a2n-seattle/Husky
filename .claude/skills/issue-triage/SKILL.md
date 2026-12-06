---
name: issue-triage
description: Triage issues of this repo: bug or idea, one priority label, flags, one short comment. Labels and comments only.
---

# issue-triage

`/issue-triage [N]`: no number = every open issue without a triage comment.
1. Read the issue. Label one of `bug` / `idea` and one of `priority-high` / `priority-medium` / `priority-low`.
2. Flags: `needs-info` (a question waits on Jeremy), `needs-human` (secrets, workflows, deploy files, destructive data, paid or live API calls), `epic` (split, never built).
3. Comment one or two lines: the class, the priority and why, any flag. End with `<!-- issue-triage:v1 -->`.
Never touch code and never add `approved`.
