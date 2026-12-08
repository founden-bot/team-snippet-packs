# QA & Bug Triage Snippet Pack for Mac

12 ready-to-use QA snippets for clean bug reproductions, severity triage, release go/no-go sign-offs, and regression verification across Linear, Jira, GitHub Issues, and Slack.

- **Audience:** QA engineers, SDETs, and product release managers on Mac
- **Live browser preview & 1-click import:** [Import into Slashtype](https://slashtype.co/app/import?pack=qa-bug-triage-testing) | [Preview on slashtype.co](https://slashtype.co/snippet-packs/qa-bug-triage-testing)
- **Files in this folder:** [`raycast.json`](./raycast.json), [`espanso.yml`](./espanso.yml), [`textexpander.csv`](./textexpander.csv)

## Shortcuts

### `/qabug` - Full bug reproduction report
```text
**Bug Report ({date})**
- **Build / Env:** [staging / prod] | [version]
- **URL / Screen:** {clipboard}
- **Steps to Reproduce:**
  1. {cursor}
  2. 
- **Expected Result:** 
- **Actual Result:** 
- **Severity:** [Blocker / High / Medium / Low]
```

### `/qago` - Release QA sign-off
```text
**QA Release Sign-Off ({date} {time})**
- **Release:** [vX.Y.Z] ({clipboard})
- **Status:** GO / HOLD
- **Smoke suite:** Passed
- **Known non-blocking issues:** {cursor}
```

### `/qahold` - Release hold / blocker alert
```text
**RELEASE HOLD ({date} {time})**
- **Blocker ticket:** {clipboard}
- **Regression observed:** {cursor}
- **Required before ship:** Fix verified on staging + green CI
```

### `/qamatrix` - Browser & viewport test matrix
```text
**Cross-Browser Verification ({date})**
- [ ] Chrome Desktop (1440px)
- [ ] Safari macOS (1440px)
- [ ] Firefox Desktop
- [ ] Mobile viewport (375px / 320px, zero horizontal overflow)
- Notes: {cursor}
```

### `/qaverif` - Verified fixed on staging
```text
Verified fixed on `[staging / prod]` build `[sha]` on {date}. Tested primary path + edge case ({cursor}). Closing ticket.
```

### `/qanorepro` - Cannot reproduce / need more info
```text
Attempted to reproduce on `[env / version]` ({date}) following the listed steps without seeing the failure. Could you share: account ID, exact timestamp, and a short screen recording or console log?
```

### `/qadup` - Duplicate bug link
```text
Closing as duplicate of {clipboard}. Added this report's reproduction context and affected customer count to the parent ticket.
```

### `/qaa11y` - Accessibility quick audit checklist
```text
**Accessibility Check ({date})**
- [ ] Full keyboard tab order + visible focus rings
- [ ] Form inputs have explicit labels + error `role="alert"`
- [ ] Contrast passes WCAG AA
- [ ] Touch targets >= 44px on mobile
- Findings: {cursor}
```

### `/qaapi` - API contract edge-case checklist
```text
**API Edge-Case Pass ({date})**
- [ ] Unauthenticated -> 401
- [ ] Wrong tenant / unauthorized -> 403
- [ ] Malformed JSON / missing fields -> 400
- [ ] Idempotency / double-submit safe
- Notes: {cursor}
```

### `/qareset` - Staging environment reset notice
```text
Heads up team: resetting staging seed data at {time} ({date}) for [reason]. Expect a 2-minute blip on staging tests.
```

### `/qasev` - Triage severity justification
```text
Triaged as **P[1/2/3]** on {date}: affects [scope of users], workaround available: [Yes / No]. Targeting [sprint / release]: {cursor}
```

### `/qahotfix` - Hotfix verification summary
```text
**Hotfix Verified ({date} {time})**
- **PR / Commit:** {clipboard}
- **Verified on production:** {cursor}
- **Logs / Error rate:** Clean after deploy
```

---
Licensed under [CC BY 4.0](../../LICENSE) by [Slashtype](https://slashtype.co). Sync across 5 Macs for [$39 once](https://slashtype.co/pricing) or 25 team Macs for [$240/yr flat](https://slashtype.co/teams).
