# Zendesk & Intercom Support Snippet Pack for Mac

12 high-velocity support snippets built for teams juggling Zendesk, Intercom, Slack Connect, Linear, and Gmail. Keep one canonical macro library across 25 Macs for $240/yr flat instead of paying $60 to $120 per agent.

- **Audience:** Zendesk, Intercom, Front, and Help Scout support teams on Mac
- **Live browser preview & 1-click import:** [Import into Slashtype](https://slashtype.co/app/import?pack=zendesk-intercom-support-pack) | [Preview on slashtype.co](https://slashtype.co/snippet-packs/zendesk-intercom-support-pack)
- **Files in this folder:** [`raycast.json`](./raycast.json), [`espanso.yml`](./espanso.yml), [`textexpander.csv`](./textexpander.csv)

## Shortcuts

### `/zhello` - Intercom live-chat warm greeting
```text
Hi [first name], thanks for reaching out! I am checking your workspace ([workspace name]) right now and will follow up here within [10] minutes.
```

### `/zsla` - Zendesk priority SLA acknowledgment
```text
Hi [first name],

We received your Priority [P1/P2] ticket (#[ticket ID]) on {date} at {time}. Our on-call support engineer is investigating now, and you will get our next update within [30] minutes.

Best,
[Your name]
```

### `/zhar` - Request HAR file and console logs
```text
Hi [first name],

To trace this quickly, could you capture a browser HAR file while reproducing the issue?
1. Open DevTools (Cmd+Option+I) > Network tab
2. Check Preserve log, then reproduce the action
3. Click Export HAR and attach it here (redact any auth tokens first)

Thanks,
[Your name]
```

### `/zsso` - SSO / SAML login troubleshooting
```text
Hi [first name],

Most SSO sign-in errors come from a mismatched ACS URL or NameID format. Please confirm in your IdP ([Okta / Entra ID / Google Workspace]):
- ACS URL: [ACS URL]
- Entity ID: [Entity ID]
- NameID Format: EmailAddress

Send a screenshot of the exact SAML error if it persists.

Best,
[Your name]
```

### `/zseats` - Seat upgrade or pro-rated invoice explanation
```text
Hi [first name],

Adding [count] seats takes effect immediately and is prorated for the remainder of your current billing cycle (ending [date]). Updated invoices appear automatically in Settings > Billing.

Best,
[Your name]
```

### `/zeng` - Linear / Jira engineering handoff summary
```text
**Customer Impact:** [Company] ([plan], [seats] users)
**Ticket:** {clipboard}
**Observed ({date}):** {cursor}
**Expected:** 
**Workaround shared:** [Yes / No]
```

### `/zwork` - Known issue workaround share
```text
Hi [first name],

We confirmed this is a known issue our engineers are actively fixing (ref #[bug ID]). In the meantime, you can work around it by:
1. {cursor}

I have linked your ticket so you get an update the moment the fix ships.

Best,
[Your name]
```

### `/zrate` - API rate-limit guidance
```text
Hi [first name],

Your workspace hit the API rate limit ([limit] requests/minute) on {date}. Add exponential backoff honoring the `Retry-After` header, or batch requests where supported. Docs: [docs link].

Best,
[Your name]
```

### `/zhook` - Webhook signature mismatch fix
```text
Hi [first name],

Webhook signature checks fail if the JSON body is parsed and re-serialized before verification. Verify the HMAC against the raw request bytes using the current signing secret from Settings > Webhooks.

Best,
[Your name]
```

### `/zgdpr` - GDPR / data deletion confirmation
```text
Hi [first name],

Confirming we have permanently erased all personal data associated with [email / workspace] on {date} per your request, including active records and scheduled backups rotation.

Best,
[Your name]
```

### `/zsave` - Pause or downgrade retention offer
```text
Hi [first name],

Before we cancel your plan, would pausing for [1 to 3] months or stepping down to our [lower tier] keep your workspace history intact while cutting spend? Happy to set whichever option fits best.

Best,
[Your name]
```

### `/zcsat` - CSAT closing check-in
```text
Hi [first name],

Glad we got that sorted! I am closing ticket #[ticket ID] for now. Reply anytime to reopen it, and if you have 10 seconds, let us know how we did on the quick rating link below.

Best,
[Your name]
```

---
Licensed under [CC BY 4.0](../../LICENSE) by [Slashtype](https://slashtype.co). Sync across 5 Macs for [$39 once](https://slashtype.co/pricing) or 25 team Macs for [$240/yr flat](https://slashtype.co/teams).
