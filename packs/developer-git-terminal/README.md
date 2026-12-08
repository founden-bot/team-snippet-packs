# Developer, Git & Terminal Snippets for Mac

15 developer snippets for iTerm2, Ghostty, Warp, Terminal.app, VS Code, Cursor, GitHub, and Linear. Multi-line blocks paste cleanly without triggering accidental Returns.

- **Audience:** Software engineers, SREs, and Mac terminal power users
- **1-Click Import into Slashtype:** [Import all 15 shortcuts](https://slashtype.co/app/import?pack=developer-git-terminal)
- **Interactive Web Preview:** [slashtype.co/snippet-packs/developer-git-terminal](https://slashtype.co/snippet-packs/developer-git-terminal)
- **Migrate from TextExpander / Alfred / Raycast / Espanso:** [Browser CSV Importer & Savings Calculator](https://slashtype.co/import-snippets)
- **Plans:** Free for 20 snippets on 1 Mac | [$39 once for life (5 Macs)](https://slashtype.co/pricing) | [$240/yr flat Team (up to 25 Macs)](https://slashtype.co/teams)

## Included Files
- `raycast.json` (Raycast & Slashtype JSON)
- `espanso.yml` (Espanso YAML)
- `textexpander.csv` (TextExpander & aText CSV)

## Shortcuts

| Keyword | Name | Preview |
| --- | --- | --- |
| `/gfeat` | Conventional feat commit | git commit -m "feat({cursor}): " |
| `/gfix` | Conventional fix commit | git commit -m "fix({cursor}): " |
| `/grebase` | Interactive rebase on main | git fetch origin && git rebase -i origin/main |
| `/gundo` | Undo last commit keep changes | git reset --soft HEAD~1 |
| `/gclean` | Delete merged local branches | git branch --merged main \| grep -vE "^(\*\|  main$\|  master$)" \| xargs -r git branch -d |
| `/glog` | Compact Git graph log | git log --oneline --graph --decorate -n 20 |
| `/prdesc` | Pull request description template | ## Summary - {cursor}  ## Root Cause / Context -   ## Verification - [ ] Unit / integration tests pass - [ ] Type-check  |
| `/bugrep` | Bug report template | **Environment:** macOS / commit [sha] **Expected:**  **Actual:**  **Steps to reproduce:** 1. {cursor} 2.  **Logs / trace |
| `/curlpost` | cURL JSON POST command | curl -sS -X POST "{clipboard}" \   -H "Content-Type: application/json" \   -d '{"{cursor}": ""}' \| jq . |
| `/sshtun` | SSH local port forward | ssh -N -L {cursor}5432:127.0.0.1:5432 user@host |
| `/dprune` | Docker disk cleanup | docker system prune -af --volumes |
| `/portwho` | Find process listening on port | lsof -nP -iTCP:{cursor}3000 -sTCP:LISTEN |
| `/incid` | Incident status update | **Incident Update ({date})** - **Status:** Investigating / Mitigated / Resolved - **Impact:** {cursor} - **Current actio |
| `/adr` | Architecture decision record (ADR) | # ADR: {cursor} Date: {date} Status: Proposed  ## Context  ## Decision  ## Alternatives Considered  ## Consequences |
| `/crnit` | Code review nitpick prefix | nit (non-blocking): {cursor} |
