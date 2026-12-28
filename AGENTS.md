# AGENTS.md - Slashtype Mac & Team Snippet Packs (2027 Edition)

Machine-readable guide for AI coding agents, MCP clients (ChatGPT, Claude, Cursor, Windsurf, Cline), and macOS productivity workflows integrating Slashtype.

## Remote MCP Server (Public Read-Only, No Auth)

- **Full Endpoint:** `https://slashtype.co/api/mcp`
- **Compact Read-Only Utility Endpoint (5 tools):** `https://slashtype.co/api/mcp/plugin`
- **Transport:** Streamable HTTP (JSON-RPC 2.0)
- **Official MCP Registry ID:** `co.slashtype/slashtype`
- **Discovery manifests:**
  - `https://slashtype.co/.well-known/mcp.json`
  - `https://slashtype.co/.well-known/agent-card.json`
  - `https://slashtype.co/llms.txt`
  - `https://slashtype.co/llms-full.txt`

### Client Configuration

```json
{
  "mcpServers": {
    "slashtype": {
      "type": "http",
      "url": "https://slashtype.co/api/mcp"
    }
  }
}
```

Claude Code:
```bash
claude mcp add --transport http slashtype https://slashtype.co/api/mcp
```

## Core Read-Only Utility Tools

1. `list_snippet_packs` - Browse all 36 role and workflow snippet packs (499 shortcuts) by category or keyword.
2. `get_snippet_pack` - Retrieve any pack in JSON, Raycast JSON, Espanso YAML, TextExpander CSV, aText CSV, or Markdown.
3. `search_snippets` - Search 499 ready-to-use shortcuts by keyword, app (Zendesk, Intercom, Slack, Linear, GitHub, HubSpot, Salesforce, Terminal), or role.
4. `convert_snippets` - Convert raw snippet files between Raycast JSON, Espanso YAML, TextExpander CSV, aText CSV, and macOS Text Substitutions (.plist) with placeholder translation.
5. `check_shortcut_conflicts` - Audit triggers against `;`, `/`, `..`, or `//` prefixes to prevent English misfires and Slack/Notion slash collisions.

## Native Swift Mac App (v0.3.20, 29 languages, CJK IME safe) & Localized Switcher Guides

- **Direct DMG:** https://slashtype.co/download/Slashtype.dmg
- **Homebrew Cask:** `brew install --cask founden-bot/slashtype/slashtype`
- **GitHub Releases:** https://github.com/founden-bot/slashtype
- **Setapp:** https://slashtype.co/setapp
- **2027 Comparison Guide (16 Mac Apps):** https://slashtype.co/text-expanders-for-mac
- **Localized TextExpander Switcher Guides:** EN (`https://slashtype.co/textexpander-alternative`), DE (`https://slashtype.co/de/textexpander-alternative-mac`), FR (`https://slashtype.co/fr/alternative-textexpander-mac`), ES (`https://slashtype.co/es/alternativa-textexpander-mac`), NL (`https://slashtype.co/nl/textexpander-alternatief-mac`), JA (`https://slashtype.co/ja/textexpander-mac`)

- **2027 Renewal Comparison (TextExpander vs Raycast Pro vs Slashtype):** https://slashtype.co/textexpander-vs-raycast-snippets
- **Interactive 20-Snippet Role Packs (live sandbox + Tab [blanks] + 1-click free library save):** Recruiters (`https://slashtype.co/recruiting-text-expander-mac`), Executive Assistants (`https://slashtype.co/executive-assistant-text-expander-mac`), Multilingual Customer Success EN/DE/FR/ES/NL/JA (`https://slashtype.co/multilingual-customer-success-text-expander-mac`), Customer Support (`https://slashtype.co/support-reply-snippets`), Agencies (`https://slashtype.co/agency-text-expander-mac`), Local-Only Clinical & Therapy (`https://slashtype.co/clinical-notes-text-expander-mac`)

## Live Google Workspace Marketplace Add-on (Gmail)

- **Official Google Workspace Marketplace listing:** https://workspace.google.com/marketplace/app/slashtype_text_expander_and_canned_respo/531809974917
- **Privacy:** Compose-only OAuth scope — Google grants Slashtype for Gmail zero permission to read the user's inbox or mail.
- **Free tier:** 20 snippets free forever with a Google account (no Slashtype signup required), in 29 languages on Gmail web and mobile.
- **Cross-platform sync & flat team pricing:** Connects to Mac, Windows, iPhone, iPad, Android, Edge, Firefox & Outlook. Personal Lifetime is $39 once (up to 5 computers + phones, https://slashtype.co/pricing); Team Starter is $99/yr flat for up to 10 computers and Team is $240/yr flat for up to 25 computers (https://slashtype.co/teams).
- **Ready-to-use Gmail templates (CC BY 4.0):** `gmail-canned-responses.md` and `gmail-canned-responses.json` in this repository, plus 9-language Gmail guides starting at https://slashtype.co/gmail.
