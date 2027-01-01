# Intercom Inbox Customer Support Macros (18 Ready Replies, CC BY 4.0)

Free, copyable support replies built for **Intercom Inbox** (including smooth handoffs from **Fin AI**, billing, triage, incident updates, and Tier-2 escalations) using native Intercom placeholders (`{contact.first_name}`, `{admin.name}`, `{date}`, `{time}`) and fill-in `[blanks]`.

- **Install live on Intercom App Store:** [Slashtype: Text Expander on Intercom App Store](https://www.intercom.com/app-store/apps/slashtype-text-expander-snippets) (App `232376`, Canvas Kit sidebar app — 20 free workspace snippets with **no Slashtype account needed**)
- **Setup & privacy details:** [slashtype.co/intercom](https://slashtype.co/intercom) (uses only workspace ID + open contact/teammate name when clicked; never reads or stores conversation messages, attachments, or email addresses)
- **Sync the same library outside Intercom:** Connect one flat-rate shared library across Intercom, Gmail ([Google Workspace Marketplace `531809974917`](https://workspace.google.com/marketplace/app/slashtype_text_expander_and_canned_respo/531809974917)), Zendesk, Crisp, LiveChat, Slack, Outlook, Mac, Windows, and Chrome/Edge/Firefox — **$99/yr flat for 10 computers (Team Starter)** or **$240/yr flat for 25 computers (Team)**, or **$39 once for life** (Personal, 5 computers).

## Try your existing Intercom macros with two coworkers

In Intercom, open **Settings → Inbox → Macros → Export content → Shared macros**. [Preview the CSV in your browser](https://slashtype.co/import-team-replies?utm_source=github-packs&utm_medium=readme&utm_campaign=team_import&utm_content=intercom). Only rows marked Everyone qualify. Choose two plain text replies and check names, links and any missing images. Actions such as assigning a conversation stay in Intercom.

Use separate free accounts for the [three-person web test](README.md#test-two-replies-your-team-already-uses). If you later connect the Inbox panel, everyone using that panel can see the connected library. Use a dedicated account with replies safe for the whole workspace.

## Intercom Native Macros vs. Slashtype for Intercom

| Capability | Intercom Native Macros | TextExpander Business | Slashtype for Intercom + Team |
|---|---|---|---|
| Works in Intercom Inbox sidebar | Yes | Browser extension only | Yes (official Intercom App Store Canvas Kit app) |
| Same replies in Gmail, Slack, Mac, Windows & Browser | No (Intercom-only) | Yes | Yes (one synced library across all apps) |
| Dynamic `{contact.first_name}`, `{admin.name}`, `{date}` + `[blanks]` | Partial | Manual fill-ins | Yes (auto-fills contact/teammate names + inline blanks) |
| Stores Intercom messages or customer emails | Inside Intercom | Cloud sync | Never (zero message bodies or emails read/stored) |
| Price for a 10-agent support team | Included (Intercom only) | $1,200/yr ($10/user/mo) | **$99/yr flat** (Team Starter) |
| Price for a 25-agent support team | Included (Intercom only) | $3,000/yr ($10/user/mo) | **$240/yr flat** (Team) |

## 18 Copy-Ready Intercom Support Replies

### `/ic-hi` — Warm Intercom Greeting (Triage)
```text
Hi {contact.first_name}, thanks for reaching out! I'm {admin.name} and I'm looking into this for you right now.
```

### `/ic-check` — Checking Account Details (Triage)
```text
Hi {contact.first_name}, thanks for the details. I'm checking [account or order number] now and will update you within [timeframe, e.g. 15 minutes]. — {admin.name}
```

### `/ic-repro` — Request Repro Steps & Browser (Technical)
```text
Hi {contact.first_name}, to pinpoint what's happening, could you share:
1. The exact page URL or screen
2. Your browser/app version
3. A quick screenshot or the time you saw the error (UTC)?

Once I have that, I'll trace it right away. — {admin.name}
```

### `/ic-escalate` — Escalate to Engineering (Tier 2) (Technical)
```text
Hi {contact.first_name}, I reproduced this and logged ticket [ticket id] with our engineering team on {date}. I'll keep this conversation open and reply here as soon as the fix ships. — {admin.name}
```

### `/ic-bugfix` — Bug Fixed Notification (Technical)
```text
Hi {contact.first_name}, good news — the fix for [issue summary] is live as of {date}. Could you hard-refresh once and confirm everything looks right on your side? — {admin.name}
```

### `/ic-refund` — Refund Processed (Billing)
```text
Hi {contact.first_name}, I've processed a full refund for [invoice or order number] today ({date}). Funds typically appear back on your card within 3–5 business days. Let me know if you need an updated receipt. — {admin.name}
```

### `/ic-invoice` — VAT / Billing Receipt Sent (Billing)
```text
Hi {contact.first_name}, I've updated the billing details for [company name] and emailed the updated PDF invoice for [billing period] to [billing email]. Let me know if finance needs anything else. — {admin.name}
```

### `/ic-cancel` — Subscription Cancelled Cleanly (Billing)
```text
Hi {contact.first_name}, I've cancelled your plan as requested so you won't be billed again. Your workspace remains active through [end date], and you can export your data anytime before then. — {admin.name}
```

### `/ic-trial` — Extend Free Trial (Billing)
```text
Hi {contact.first_name}, happy to give your team more time to evaluate — I've extended your trial by [number] days through [new end date]. Shout if you want a quick walkthrough of [feature]. — {admin.name}
```

### `/ic-access` — SSO / Workspace Invite Reset (Account)
```text
Hi {contact.first_name}, I just resent the workspace invitation to [teammate email] and cleared the expired session. Please ask them to accept the link within 24 hours and let me know if SSO still blocks them. — {admin.name}
```

### `/ic-2fa` — 2FA Recovery Verification (Account)
```text
Hi {contact.first_name}, to safely reset 2FA on your account, please confirm: (1) the email on file, (2) the workspace name, and (3) the last 4 digits of the billing card or most recent invoice date. Once verified, I'll unlock access right away. — {admin.name}
```

### `/ic-export` — GDPR / Data Export Ready (Privacy)
```text
Hi {contact.first_name}, your full workspace data export requested on {date} is ready in Settings > Export (link expires in 7 days). Reply here if you also need a written confirmation of deletion afterward. — {admin.name}
```

### `/ic-status` — Incident / Degraded Service Update (Incident)
```text
Hi {contact.first_name}, we're currently investigating elevated errors affecting [affected feature] (started {time} UTC). Our team is actively deploying a mitigation and posting live updates at [status page URL]. I'll follow up here once resolved. — {admin.name}
```

### `/ic-fin-handoff` — Smooth Handoff from Fin AI (Triage)
```text
Hi {contact.first_name}, I'm {admin.name} jumping in from Fin so you don't have to repeat yourself. I read the summary above and I'm checking [specific detail] right now.
```

### `/ic-feature` — Feature Request Logged (Product)
```text
Hi {contact.first_name}, appreciate you sharing that workflow! I've logged your request for [feature summary] with our product team along with your use case. In the meantime, the closest workaround is [workaround]. — {admin.name}
```

### `/ic-demo` — Book Live Team Walkthrough (Onboarding)
```text
Hi {contact.first_name}, happy to walk your team through [topic] live. Grab any 20-minute slot that fits your calendar here: [booking link]. Feel free to drop any agenda questions in advance. — {admin.name}
```

### `/ic-nudge` — Gentle Waiting-on-Customer Check-In (Follow-up)
```text
Hi {contact.first_name}, just checking in on [topic] from earlier — did that resolve things on your side, or can I help with anything else? I'll keep this open for 48 hours. — {admin.name}
```

### `/ic-close` — Warm Resolution & Close (Follow-up)
```text
Glad we got that sorted, {contact.first_name}! I'll mark this conversation closed for now, but reply anytime and it'll reopen right in our queue. Have a great rest of your day! — {admin.name}
```

---
License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Maintained by [Slashtype](https://slashtype.co/intercom).
