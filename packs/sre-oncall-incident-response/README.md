# DevOps & SRE On-Call Incident Response Snippet Pack for Mac

12 high-signal incident response and diagnostic snippets built for Mac SREs running Terminal, iTerm2, Ghostty, Slack, PagerDuty, and Statuspage. Atomic clipboard paste never misfires Enter inside a live shell.

- **Audience:** SREs, DevOps engineers, platform engineering, and on-call incident commanders on Mac
- **1-Click Import into Slashtype:** [Import all 12 shortcuts](https://slashtype.co/app/import?pack=sre-oncall-incident-response)
- **Interactive Web Preview:** [slashtype.co/snippet-packs/sre-oncall-incident-response](https://slashtype.co/snippet-packs/sre-oncall-incident-response)
- **Migrate from TextExpander / Alfred / Raycast / Espanso:** [Browser CSV Importer & Savings Calculator](https://slashtype.co/import-snippets)
- **Plans:** Free for 20 snippets on 1 Mac | [$39 once for life (5 Macs)](https://slashtype.co/pricing) | [$240/yr flat Team (up to 25 Macs)](https://slashtype.co/teams)

## Included Files
- `raycast.json` (Raycast & Slashtype JSON)
- `espanso.yml` (Espanso YAML)
- `textexpander.csv` (TextExpander & aText CSV)

## Shortcuts

| Keyword | Name | Preview |
| --- | --- | --- |
| `/sreic` | Incident commander declaration (Slack) | :rotating_light: **INCIDENT DECLARED ({date} {time} UTC)** - **Severity:** SEV-[1/2] - **Incident Commander:** @[handle] |
| `/srestat` | External Statuspage investigating notice | **Investigating ({date} {time} UTC):** We are investigating elevated error rates / latency affecting [Component]. Engine |
| `/sremit` | External Statuspage identified & mitigating | **Identified ({date} {time} UTC):** We identified the root cause in [Component] and have deployed a mitigation / rollbac |
| `/sreres` | External Statuspage resolved notice | **Resolved ({date} {time} UTC):** Service for [Component] has been fully restored and metrics remain healthy. A full roo |
| `/srehand` | On-call shift handoff summary | **On-Call Shift Handoff ({date})** - **Outgoing -> Incoming:** @[me] -> @[next] - **Active alerts / muted monitors:** {c |
| `/srek8s` | Kubernetes crashloop & recent events triage | kubectl get pods -A --field-selector=status.phase!=Running && kubectl get events -A --sort-by='.lastTimestamp' \| tail - |
| `/sreroll` | Kubernetes rollout undo safety command | kubectl rollout status deployment/{cursor} -n prod && kubectl rollout undo deployment/ -n prod |
| `/srepg` | Postgres active & blocked queries diagnostic | SELECT pid, now() - query_start AS duration, state, wait_event_type, left(query, 120) FROM pg_stat_activity WHERE state  |
| `/sretls` | TLS certificate expiry quick check | echo \| openssl s_client -servername {cursor} -connect :443 2>/dev/null \| openssl x509 -noout -dates -subject |
| `/sremaint` | Change freeze / maintenance window notice | **Planned Maintenance ({date}):** Production deploys are frozen from [Start] to [End] UTC for [Migration/Upgrade]. Rollb |
| `/srepm` | Blameless postmortem skeleton | # Blameless Postmortem: [Incident Title] ({date})  ## Impact & Duration {cursor}  ## Timeline (UTC) - HH:MM Alert fired  |
| `/sretf` | Terraform plan review checklist | **Terraform Plan Check ({date})** - **Resources:** +[add] / ~[change] / -[destroy] - **Zero unintended stateful destroys |
