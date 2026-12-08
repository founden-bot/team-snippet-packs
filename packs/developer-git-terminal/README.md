# Developer, Git & Terminal Snippets for Mac

15 developer snippets for iTerm2, Ghostty, Warp, Terminal.app, VS Code, Cursor, GitHub, and Linear. Multi-line blocks paste cleanly without triggering accidental Returns.

- **Audience:** Software engineers, SREs, and Mac terminal power users
- **Live browser preview & 1-click import:** [Import into Slashtype](https://slashtype.co/app/import?pack=developer-git-terminal) | [Preview on slashtype.co](https://slashtype.co/snippet-packs/developer-git-terminal)
- **Files in this folder:** [`raycast.json`](./raycast.json), [`espanso.yml`](./espanso.yml), [`textexpander.csv`](./textexpander.csv)

## Shortcuts

### `/gfeat` - Conventional feat commit
```text
git commit -m "feat({cursor}): "
```

### `/gfix` - Conventional fix commit
```text
git commit -m "fix({cursor}): "
```

### `/grebase` - Interactive rebase on main
```text
git fetch origin && git rebase -i origin/main
```

### `/gundo` - Undo last commit keep changes
```text
git reset --soft HEAD~1
```

### `/gclean` - Delete merged local branches
```text
git branch --merged main | grep -vE "^(\*|  main$|  master$)" | xargs -r git branch -d
```

### `/glog` - Compact Git graph log
```text
git log --oneline --graph --decorate -n 20
```

### `/prdesc` - Pull request description template
```text
## Summary
- {cursor}

## Root Cause / Context
- 

## Verification
- [ ] Unit / integration tests pass
- [ ] Type-check and lint clean
- [ ] Verified locally or on staging
```

### `/bugrep` - Bug report template
```text
**Environment:** macOS / commit [sha]
**Expected:** 
**Actual:** 
**Steps to reproduce:**
1. {cursor}
2. 
**Logs / trace:**
```

```
```

### `/curlpost` - cURL JSON POST command
```text
curl -sS -X POST "{clipboard}" \
  -H "Content-Type: application/json" \
  -d '{"{cursor}": ""}' | jq .
```

### `/sshtun` - SSH local port forward
```text
ssh -N -L {cursor}5432:127.0.0.1:5432 user@host
```

### `/dprune` - Docker disk cleanup
```text
docker system prune -af --volumes
```

### `/portwho` - Find process listening on port
```text
lsof -nP -iTCP:{cursor}3000 -sTCP:LISTEN
```

### `/incid` - Incident status update
```text
**Incident Update ({date})**
- **Status:** Investigating / Mitigated / Resolved
- **Impact:** {cursor}
- **Current action:** 
- **Next update:** in 30 minutes
```

### `/adr` - Architecture decision record (ADR)
```text
# ADR: {cursor}
Date: {date}
Status: Proposed

## Context

## Decision

## Alternatives Considered

## Consequences
```

### `/crnit` - Code review nitpick prefix
```text
nit (non-blocking): {cursor}
```

---
Licensed under [CC BY 4.0](../../LICENSE) by [Slashtype](https://slashtype.co). Sync across 5 Macs for [$39 once](https://slashtype.co/pricing) or 25 team Macs for [$240/yr flat](https://slashtype.co/teams).
