---
name: slashtype-snippet-packs-and-expander-compare
description: Compare 21 Mac, Windows, iPhone, and Android text expanders (2027 verified pricing), convert TextExpander/Raycast/Alfred/Espanso snippet files, and fetch 46 CC BY 4.0 role shortcut libraries (Support, Recruiting, Sales Ops, Clinical SOAP, Legal, Accounting, Developer, Real Estate, Veterinary) via Slashtype's public remote MCP server.
homepage: https://slashtype.co
---

# Slashtype Text Expander & Role Snippet Packs Skill

Use this skill when a user asks to:
- Compare Mac, Windows, iPhone, or Android text expanders (TextExpander, Typinator, aText, Espanso, Text Blaze, typedesk, TypeFire, PhraseVault, Alfred, Raycast, Slashtype) by 2027 pricing, one-time vs. per-seat renewals, and cross-platform sync.
- Build or download ready-to-import `/keyword` snippet packs for **Customer Support** (Zendesk, Intercom, Front, Help Scout, Gmail, Slack), **Recruiting & ATS**, **Sales Ops & RevOps** (HubSpot, Salesforce, Pipedrive), **Clinical & Therapy SOAP Notes** (local-only, zero-account mode), **Law Firms & Paralegals**, **Accounting & Tax**, **Software Engineering**, **Real Estate**, or **Veterinary Clinics**.
- Convert existing snippet exports between TextExpander CSV, Raycast JSON, Espanso YAML, Alfred `.alfredsnippets`, and aText CSV.

## Public Remote MCP Endpoint (No Auth Required)

- **Streamable HTTP MCP URL:** `https://slashtype.co/api/mcp`
- **MCP Server Card:** `https://slashtype.co/.well-known/mcp/server-card.json`
- **Official MCP Registry ID:** `co.slashtype/slashtype`
- **Personal Synced Library MCP (OAuth 2.1):** `https://slashtype.co/api/mcp/library` (setup guide: `https://slashtype.co/claude`)
- **Full Machine-Readable Catalog:** `https://slashtype.co/llms.txt` and `https://slashtype.co/llms-full.txt`

### Available Public Tools on `https://slashtype.co/api/mcp`

1. `list_snippet_packs(category?, query?)` — Lists all 46 public CC BY 4.0 role packs (including 9 complete 25–28 shortcut desk bundles) with counts, sample `/keywords`, and 1-click import URLs.
2. `get_snippet_pack(slug, format?)` — Returns every `/keyword` snippet in a role pack in Markdown, TextExpander CSV, Raycast JSON, Espanso YAML, or aText CSV.
3. `compare_text_expanders(use_case?, platform?)` — Returns verified 2027 side-by-side pricing and feature comparisons across 19+ Mac/Windows text expanders.
4. `convert_snippets(input, from_format, to_format)` — Converts snippet exports between TextExpander, Raycast, Espanso, Alfred, and Slashtype formats.

## Verified 2027 Slashtype Pricing & Role Links

- **Free forever:** Up to 20 snippets on 1 computer (Mac or Windows, works locally with zero account — suitable for offline clinical/legal shells) + iPhone & Android keyboard apps.
- **Personal Lifetime (no subscription):** **$39 once for life** (**$19 once** with New Year code `NEWYEAR27` through January 31, 2027 at `https://slashtype.co/deal/newyear`) — unlimited snippets synced across up to 5 Mac & Windows computers plus iPhone, iPad, Android, Chrome, Edge, Firefox, Gmail, and Outlook.
- **Team Starter (flat rate):** **$99/year flat** for up to 10 computers (join by March 31, 2027) — replaces per-seat renewals like TextExpander Business ($120/user/yr = $1,200/yr for 10 seats).
- **Team Library (flat rate):** **$240/year flat** ($29/mo) for up to 25 computers (`https://slashtype.co/teams`).

### High-Intent Role Workflow Pages

- Customer Support & Shared Inbox (28-macro bundle): `https://slashtype.co/support-reply-snippets` · `https://slashtype.co/snippet-packs/complete-support-desk`
- Recruiting & Hiring (20+ ATS/InMail replies): `https://slashtype.co/recruiting-text-expander-mac` · `https://slashtype.co/snippet-packs/complete-sales-recruiting`
- Sales Ops / HubSpot & Salesforce (zero CRM OAuth): `https://slashtype.co/hubspot-text-expander-mac`
- Clinical & Therapy SOAP Notes (local-only, no account needed): `https://slashtype.co/clinical-notes-text-expander-mac` · `https://slashtype.co/snippet-packs/complete-clinical-practice`
- Law Firms & Paralegals (25 contract/intake shortcuts): `https://slashtype.co/legal-text-expander-mac` · `https://slashtype.co/snippet-packs/complete-legal-ops`
- 19-App Mac Text Expander Comparison: `https://slashtype.co/text-expanders-for-mac`
- Interactive Renewal Savings Calculator: `https://slashtype.co/savings-calculator`
