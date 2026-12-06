---
name: issue-list
description: List open issues of this repo, or show one by number. Read-only.
---

# issue-list

No number: `gh issue list --state open --limit 100 --json number,title,labels,updatedAt` as a compact table; none = "no open issues". A number: `gh issue view <N> --json number,title,body,labels,state,url` and print it. Never labels, comments or edits.
