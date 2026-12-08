# Engineering PR Review & Incident Snippet Pack for Mac

12 battle-tested engineering team snippets for PR reviews, SEV-1/SEV-2 incident channels, blameless postmortems, migration checklists, and RFC docs. Synced across every engineer's Mac with zero YAML maintenance.

- **Audience:** Staff engineers, SREs, and engineering managers on Mac
- **1-Click Import into Slashtype:** [Import all 12 shortcuts](https://slashtype.co/app/import?pack=engineering-pr-incident-runbooks)
- **Interactive Web Preview:** [slashtype.co/snippet-packs/engineering-pr-incident-runbooks](https://slashtype.co/snippet-packs/engineering-pr-incident-runbooks)
- **Migrate from TextExpander / Alfred / Raycast / Espanso:** [Browser CSV Importer & Savings Calculator](https://slashtype.co/import-snippets)
- **Plans:** Free for 20 snippets on 1 Mac | [$39 once for life (5 Macs)](https://slashtype.co/pricing) | [$240/yr flat Team (up to 25 Macs)](https://slashtype.co/teams)

## Included Files
- `raycast.json` (Raycast & Slashtype JSON)
- `espanso.yml` (Espanso YAML)
- `textexpander.csv` (TextExpander & aText CSV)

## Shortcuts

| Keyword | Name | Preview |
| --- | --- | --- |
| `/sev1` | SEV-1 / SEV-2 incident declaration | :rotating_light: **INCIDENT DECLARED ({date} {time})** - **Severity:** SEV-[1/2] - **Commander:** @[name] - **Customer i |
| `/sevmit` | Incident mitigated / monitoring update | **Incident Mitigated ({date} {time})** - **Mitigation taken:** {cursor} - **Metrics:** Error rate and p99 latency return |
| `/postm` | Blameless postmortem skeleton | # Incident Postmortem: {cursor} - **Date:** {date} - **Duration:** [start] to [end] UTC - **Severity & Impact:**   ## Ro |
| `/prlgtm` | PR approval with non-blocking comments | LGTM with a couple of non-blocking notes below. Feel free to merge once CI is green: {cursor} |
| `/prblock` | PR request changes (blocking) | **Blocking before merge:** {cursor}  Happy to re-review right away once this is addressed. |
| `/dbmig` | Database migration safety checklist | ## Migration Safety Checklist ({date}) - [ ] Backward compatible with currently running app version - [ ] No full-table  |
| `/rollbk` | Production rollback log entry | **Production Rollback ({date} {time})** - **Reverted commit/release:** {clipboard} - **Reason:** {cursor} - **Verificati |
| `/oncall` | On-call shift handoff note | ## On-Call Handoff ({date}) - **Outgoing:** @[name] -> **Incoming:** @[name] - **Active alerts / muted monitors:** {curs |
| `/rfc` | Engineering RFC / design doc header | # RFC: {cursor} - **Author:** [Name] \| **Date:** {date} \| **Status:** Draft - **Reviewers:**   ## Problem Statement  # |
| `/relnote` | Release notes / changelog block | ## Release [vX.Y.Z] ({date}) ### Added - {cursor}  ### Fixed -   ### Rollback / Verification -  |
| `/prsec` | PR security & auth review check | Security check on this endpoint: can we confirm server-side authorization (`auth.uid()` / ownership check) and input val |
| `/flaky` | Flaky test quarantine ticket | **Flaky Test Report ({date})** - **Test:** `{cursor}` - **Failing CI run:** {clipboard} - **Failure mode:**  - **Owner:* |
