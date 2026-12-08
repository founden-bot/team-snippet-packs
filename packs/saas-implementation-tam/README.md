# SaaS Implementation & Technical Onboarding Pack for Mac

12 ready-to-use SaaS implementation templates for kickoff agendas, data migration checks, SSO/SCIM provisioning, UAT sign-offs, and go-live handoffs across Slack Connect, email, and project trackers.

- **Audience:** Implementation managers, solutions engineers, and TAMs on Mac
- **Live browser preview & 1-click import:** [Import into Slashtype](https://slashtype.co/app/import?pack=saas-implementation-tam) | [Preview on slashtype.co](https://slashtype.co/snippet-packs/saas-implementation-tam)
- **Files in this folder:** [`raycast.json`](./raycast.json), [`espanso.yml`](./espanso.yml), [`textexpander.csv`](./textexpander.csv)

## Shortcuts

### `/impkick` - Implementation kickoff agenda
```text
Hi [first name],

Excited to kick off your [Company] rollout on [date and time zone]. Proposed 45-minute agenda:
1. Success goals & target go-live ([target date])
2. Technical prerequisites (SSO, data import, permissions)
3. Weekly milestone plan and owners

Pre-work checklist: [URL]

Best,
[Your name]
```

### `/impstat` - Weekly implementation status pulse
```text
**Weekly Rollout Update ({date})**
- **Overall Status:** On Track / At Risk (Target Go-Live: [date])
- **Completed this week:** {cursor}
- **Up next:** 
- **Items needed from your team:** 
```

### `/impmig` - Data migration CSV/API validation checklist
```text
Hi [first name],

Before we run the production import on [date], please confirm:
- Sample export uploaded to [secure link]
- Required IDs & date formats (ISO-8601) checked
- Owner assigned to spot-check 20 imported records in staging

Best,
[Your name]
```

### `/impscim` - SSO & SCIM setup instructions
```text
Hi [first name],

Here are the coordinates to connect SAML SSO and SCIM user provisioning:
- Setup guide: [docs URL]
- Test user email: [email]
- Once configured in your IdP, reply with your metadata XML (or URL) and we will enable it in staging first.

Best,
[Your name]
```

### `/impuat` - Sandbox / UAT test script handoff
```text
Hi [first name],

Your staging environment is ready for UAT ({clipboard}). Please run through these core flows by [date]:
1. Admin SSO login & role permissions
2. Primary daily workflow ({cursor})
3. Reporting / export check

Log any edge cases directly in our shared Slack channel.
```

### `/imptrain` - Admin training session recap
```text
Hi team,

Thanks for joining today's ({date}) admin training! Recording & resources:
- Recording: {clipboard}
- Quick-start guide for end users: [URL]
- Support escalation path: [email / Slack]

Let us know any questions ahead of launch!
```

### `/impgo` - Go-live readiness sign-off
```text
**Go-Live Readiness Check ({date})**
- [ ] Data migration validated
- [ ] SSO / roles tested
- [ ] End-user launch email scheduled
- [ ] Hypercare support window confirmed ([dates])

Reply with a quick thumbs-up to green-light launch!
```

### `/impscope` - Scope change / phase-2 parking lot
```text
Great suggestion, [first name]. To protect your [date] go-live date, let us keep Phase 1 focused on the core launch items and log [requested item] into our Phase-2 backlog right after launch.
```

### `/impblk` - Blocked prerequisite gentle escalation
```text
Hi [first name],

Flagging that [prerequisite item] is now our critical path for hitting the [target date] go-live. Could we loop in [IT / Security owner] today so we keep launch on schedule?

Best,
[Your name]
```

### `/impslack` - Slack Connect channel welcome
```text
Welcome to our shared rollout channel! Use this space for quick implementation questions, screenshots, and milestone updates. For urgent production outages after launch, always tag [support email / portal].
```

### `/imphyper` - Post-launch hypercare check-in
```text
Hi [first name],

Now that your team has been live for [5] days, how is adoption looking? Sharing quick usage highlights ({cursor}) and happy to tune any workflows on our check-in this [day].
```

### `/impgrad` - Graduation handoff to ongoing CSM
```text
Hi [first name],

Congratulations on a smooth rollout! With [Company] live and running cleanly as of {date}, I am formally handing day-to-day partnership over to [CSM name] (cc'd), who already has full context on your setup and Phase-2 goals.

Best,
[Your name]
```

---
Licensed under [CC BY 4.0](../../LICENSE) by [Slashtype](https://slashtype.co). Sync across 5 Macs for [$39 once](https://slashtype.co/pricing) or 25 team Macs for [$240/yr flat](https://slashtype.co/teams).
