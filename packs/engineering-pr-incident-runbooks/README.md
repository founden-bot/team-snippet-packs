# Engineering PR Review & Incident Snippet Pack for Mac

12 battle-tested engineering team snippets for PR reviews, SEV-1/SEV-2 incident channels, blameless postmortems, migration checklists, and RFC docs. Synced across every engineer's Mac with zero YAML maintenance.

- **Audience:** Staff engineers, SREs, and engineering managers on Mac
- **Live browser preview & 1-click import:** [Import into Slashtype](https://slashtype.co/app/import?pack=engineering-pr-incident-runbooks) | [Preview on slashtype.co](https://slashtype.co/snippet-packs/engineering-pr-incident-runbooks)
- **Files in this folder:** [`raycast.json`](./raycast.json), [`espanso.yml`](./espanso.yml), [`textexpander.csv`](./textexpander.csv)

## Shortcuts

### `/sev1` - SEV-1 / SEV-2 incident declaration
```text
:rotating_light: **INCIDENT DECLARED ({date} {time})**
- **Severity:** SEV-[1/2]
- **Commander:** @[name]
- **Customer impact:** {cursor}
- **Affected service:** [service]
- **Status page:** [URL]
- **Next update:** in 15 minutes
```

### `/sevmit` - Incident mitigated / monitoring update
```text
**Incident Mitigated ({date} {time})**
- **Mitigation taken:** {cursor}
- **Metrics:** Error rate and p99 latency returning to baseline
- **Monitoring window:** Watching for 30 minutes before declaring resolved
- **Postmortem owner:** @[name]
```

### `/postm` - Blameless postmortem skeleton
```text
# Incident Postmortem: {cursor}
- **Date:** {date}
- **Duration:** [start] to [end] UTC
- **Severity & Impact:** 

## Root Cause

## Timeline (UTC)
- HH:MM - 

## What Went Well / What Got Lucky

## Action Items (Owner + Due Date)
- [ ] 
```

### `/prlgtm` - PR approval with non-blocking comments
```text
LGTM with a couple of non-blocking notes below. Feel free to merge once CI is green: {cursor}
```

### `/prblock` - PR request changes (blocking)
```text
**Blocking before merge:** {cursor}

Happy to re-review right away once this is addressed.
```

### `/dbmig` - Database migration safety checklist
```text
## Migration Safety Checklist ({date})
- [ ] Backward compatible with currently running app version
- [ ] No full-table lock on hot tables (CREATE INDEX CONCURRENTLY / expand-contract)
- [ ] Rollback plan verified: {cursor}
- [ ] Tested against staging row volume
```

### `/rollbk` - Production rollback log entry
```text
**Production Rollback ({date} {time})**
- **Reverted commit/release:** {clipboard}
- **Reason:** {cursor}
- **Verification:** Health checks green, error budget stabilized
- **Follow-up issue:** #[id]
```

### `/oncall` - On-call shift handoff note
```text
## On-Call Handoff ({date})
- **Outgoing:** @[name] -> **Incoming:** @[name]
- **Active alerts / muted monitors:** {cursor}
- **Open incidents / risky deploys:** None
- **Follow-ups from this shift:** 
```

### `/rfc` - Engineering RFC / design doc header
```text
# RFC: {cursor}
- **Author:** [Name] | **Date:** {date} | **Status:** Draft
- **Reviewers:** 

## Problem Statement

## Proposed Design

## Security, Reliability & Cost Impact

## Rollout & Rollback Plan
```

### `/relnote` - Release notes / changelog block
```text
## Release [vX.Y.Z] ({date})
### Added
- {cursor}

### Fixed
- 

### Rollback / Verification
- 
```

### `/prsec` - PR security & auth review check
```text
Security check on this endpoint: can we confirm server-side authorization (`auth.uid()` / ownership check) and input validation are enforced before {cursor}?
```

### `/flaky` - Flaky test quarantine ticket
```text
**Flaky Test Report ({date})**
- **Test:** `{cursor}`
- **Failing CI run:** {clipboard}
- **Failure mode:** 
- **Owner:** @[name]
```

---
Licensed under [CC BY 4.0](../../LICENSE) by [Slashtype](https://slashtype.co). Sync across 5 Macs for [$39 once](https://slashtype.co/pricing) or 25 team Macs for [$240/yr flat](https://slashtype.co/teams).
