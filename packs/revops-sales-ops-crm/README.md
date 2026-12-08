# RevOps & Sales Ops CRM Snippet Pack for Mac

12 structured RevOps templates for MEDDPICC opportunity notes, deal-desk discount approvals, QBR hygiene, renewal alerts, and quote handoffs across Salesforce, HubSpot, Slack, and email.

- **Audience:** RevOps leads, Deal Desk, and Sales Ops managers on Mac
- **Live browser preview & 1-click import:** [Import into Slashtype](https://slashtype.co/app/import?pack=revops-sales-ops-crm) | [Preview on slashtype.co](https://slashtype.co/snippet-packs/revops-sales-ops-crm)
- **Files in this folder:** [`raycast.json`](./raycast.json), [`espanso.yml`](./espanso.yml), [`textexpander.csv`](./textexpander.csv)

## Shortcuts

### `/meddpicc` - MEDDPICC opportunity update
```text
MEDDPICC Snapshot ({date}):
- **Metrics:** {cursor}
- **Economic Buyer:** 
- **Decision Criteria:** 
- **Decision Process:** 
- **Paper Process:** 
- **Identify Pain:** 
- **Champion:** 
- **Competition:** 
```

### `/dealdesk` - Deal desk discount approval request
```text
**Deal Desk Approval Request ({date})**
- **Account / Opp:** [Account] ({clipboard})
- **ARR / Term:** $[amount] | [12/24/36] mo
- **Requested discount / terms:** {cursor}
- **Give-get:** [multi-year prepay / case study / sign by EOM]
- **Close date:** [date]
```

### `/wonhand` - Closed-won handoff to CS & Billing
```text
**Closed-Won Handoff ({date})**
- **Customer:** [Company] | **ARR:** $[amount]
- **Primary Champion:** [Name, email]
- **Success Criteria:** {cursor}
- **Contract / Order Form:** {clipboard}
- **Target Kickoff:** [date]
```

### `/lostnote` - Closed-lost structured postmortem
```text
**Closed-Lost Summary ({date})**
- **Primary Reason:** [Price / Missing feature / No decision / Competitor]
- **Competitor (if any):** {cursor}
- **Key Learning:** 
- **Re-engage Date:** [YYYY-MM]
```

### `/renrisk` - Renewal risk escalation brief
```text
**Renewal Risk Alert ({date})**
- **Account:** [Company] | **Renewal:** [date] | **ARR:** $[amount]
- **Risk Level:** Red / Amber
- **Driver:** {cursor}
- **Save Plan & Owner:** 
```

### `/fcast` - Weekly forecast commit update
```text
Weekly Forecast ({date})
- **Closed Won:** $[amount]
- **Commit:** $[amount]
- **Best Case:** $[amount]
- **Top Slip Risks:** {cursor}
- **Help Needed:** 
```

### `/crmclean` - CRM hygiene nudge for stale opps
```text
Hi [rep name], quick pipeline hygiene check ahead of [day]'s forecast call: [count] open opps have a past close date or empty Next Step ({clipboard}). Could you update those before [time]?
```

### `/procure` - Procurement & vendor onboarding packet
```text
Hi [first name],

Here is everything your procurement team needs to set us up as a vendor:
- Signed W-9 & banking details: [link]
- Standard MSA & DPA: [link]
- Certificate of Insurance / Security overview: [link]

Let us know your PO number once issued.

Best,
[Your name]
```

### `/expquote` - Multi-year expansion quote note
```text
Hi [first name],

Attached is the expansion order form adding [count] seats/units co-termed through [end date] (prorated total: $[amount]). Once signed, provisioning activates immediately.

Best,
[Your name]
```

### `/leadsla` - Lead routing SLA reminder
```text
Inbound hand-raiser assigned ({date} {time}): {clipboard}
- **SLA:** First personalized touch within 15 minutes
- **Notes:** {cursor}
```

### `/acctxfer` - Territory / account transfer request
```text
**Account Transfer Request ({date})**
- **Account:** [Company] ({clipboard})
- **From:** @[old owner] -> **To:** @[new owner]
- **Reason:** {cursor}
```

### `/qbrsum` - QBR executive summary note
```text
**QBR Summary ({date})**
- **Usage / Adoption:** {cursor}
- **ROI Delivered:** 
- **Open Requests:** 
- **Next Quarter Goals:** 
```

---
Licensed under [CC BY 4.0](../../LICENSE) by [Slashtype](https://slashtype.co). Sync across 5 Macs for [$39 once](https://slashtype.co/pricing) or 25 team Macs for [$240/yr flat](https://slashtype.co/teams).
