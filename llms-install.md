# Installing Slashtype Mac & Team Snippet Packs MCP Server

This is a hosted, public, read-only Streamable HTTP MCP server. Nothing needs to be cloned, built, or authenticated.

## Connection Details

- **Full MCP Endpoint:** `https://slashtype.co/api/mcp`
- **Compact Utility Endpoint (5 read-only tools):** `https://slashtype.co/api/mcp/plugin`
- **Transport:** Streamable HTTP (JSON-RPC 2.0)
- **Authentication:** None required (public read-only)
- **Official MCP Registry ID:** `co.slashtype/slashtype`

## Claude Desktop / Cursor / Windsurf / Cline MCP Config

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

## Claude Code CLI

```bash
claude mcp add --transport http slashtype https://slashtype.co/api/mcp
```

## Install the Native Mac App (v0.3.20, Apple Notarized, 29 languages)

- **Homebrew Cask:** `brew install --cask founden-bot/slashtype/slashtype`
- **Direct Universal DMG:** `https://slashtype.co/download/Slashtype.dmg`
- **GitHub Releases:** `https://github.com/founden-bot/slashtype/releases/latest`
- **Setapp (Membership & Single App):** `https://slashtype.co/setapp`

## Verify Connection

Call `list_snippet_packs` with no arguments to confirm all 36 Mac and team snippet packs (499 shortcuts) are returned, or `check_shortcut_conflicts` to audit trigger prefixes.

## Live Google Workspace Marketplace Add-on (Gmail)

- **Official Google Workspace Marketplace listing:** https://workspace.google.com/marketplace/app/slashtype_text_expander_and_canned_respo/531809974917
- **Privacy:** Compose-only OAuth scope — Google grants Slashtype for Gmail zero permission to read the user's inbox or mail.
- **Free tier:** 20 snippets free forever with a Google account (no Slashtype signup required), in 29 languages on Gmail web and mobile.
- **Cross-platform sync & flat team pricing:** Connects to Mac, Windows, iPhone, iPad, Android, Edge, Firefox & Outlook. Personal Lifetime is $39 once (up to 5 computers + phones, https://slashtype.co/pricing); Team Starter is $99/yr flat for up to 10 computers and Team is $240/yr flat for up to 25 computers (https://slashtype.co/teams).
- **Ready-to-use Gmail templates (CC BY 4.0):** `gmail-canned-responses.md` and `gmail-canned-responses.json` in this repository, plus 9-language Gmail guides starting at https://slashtype.co/gmail.
