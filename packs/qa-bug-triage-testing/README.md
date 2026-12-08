# QA & Bug Triage Snippet Pack for Mac

12 ready-to-use QA snippets for clean bug reproductions, severity triage, release go/no-go sign-offs, and regression verification across Linear, Jira, GitHub Issues, and Slack.

- **Audience:** QA engineers, SDETs, and product release managers on Mac
- **1-Click Import into Slashtype:** [Import all 12 shortcuts](https://slashtype.co/app/import?pack=qa-bug-triage-testing)
- **Interactive Web Preview:** [slashtype.co/snippet-packs/qa-bug-triage-testing](https://slashtype.co/snippet-packs/qa-bug-triage-testing)
- **Migrate from TextExpander / Alfred / Raycast / Espanso:** [Browser CSV Importer & Savings Calculator](https://slashtype.co/import-snippets)
- **Plans:** Free for 20 snippets on 1 Mac | [$39 once for life (5 Macs)](https://slashtype.co/pricing) | [$240/yr flat Team (up to 25 Macs)](https://slashtype.co/teams)

## Included Files
- `raycast.json` (Raycast & Slashtype JSON)
- `espanso.yml` (Espanso YAML)
- `textexpander.csv` (TextExpander & aText CSV)

## Shortcuts

| Keyword | Name | Preview |
| --- | --- | --- |
| `/qabug` | Full bug reproduction report | **Bug Report ({date})** - **Build / Env:** [staging / prod] \| [version] - **URL / Screen:** {clipboard} - **Steps to Re |
| `/qago` | Release QA sign-off | **QA Release Sign-Off ({date} {time})** - **Release:** [vX.Y.Z] ({clipboard}) - **Status:** GO / HOLD - **Smoke suite:** |
| `/qahold` | Release hold / blocker alert | **RELEASE HOLD ({date} {time})** - **Blocker ticket:** {clipboard} - **Regression observed:** {cursor} - **Required befo |
| `/qamatrix` | Browser & viewport test matrix | **Cross-Browser Verification ({date})** - [ ] Chrome Desktop (1440px) - [ ] Safari macOS (1440px) - [ ] Firefox Desktop  |
| `/qaverif` | Verified fixed on staging | Verified fixed on `[staging / prod]` build `[sha]` on {date}. Tested primary path + edge case ({cursor}). Closing ticket |
| `/qanorepro` | Cannot reproduce / need more info | Attempted to reproduce on `[env / version]` ({date}) following the listed steps without seeing the failure. Could you sh |
| `/qadup` | Duplicate bug link | Closing as duplicate of {clipboard}. Added this report's reproduction context and affected customer count to the parent  |
| `/qaa11y` | Accessibility quick audit checklist | **Accessibility Check ({date})** - [ ] Full keyboard tab order + visible focus rings - [ ] Form inputs have explicit lab |
| `/qaapi` | API contract edge-case checklist | **API Edge-Case Pass ({date})** - [ ] Unauthenticated -> 401 - [ ] Wrong tenant / unauthorized -> 403 - [ ] Malformed JS |
| `/qareset` | Staging environment reset notice | Heads up team: resetting staging seed data at {time} ({date}) for [reason]. Expect a 2-minute blip on staging tests. |
| `/qasev` | Triage severity justification | Triaged as **P[1/2/3]** on {date}: affects [scope of users], workaround available: [Yes / No]. Targeting [sprint / relea |
| `/qahotfix` | Hotfix verification summary | **Hotfix Verified ({date} {time})** - **PR / Commit:** {clipboard} - **Verified on production:** {cursor} - **Logs / Err |
