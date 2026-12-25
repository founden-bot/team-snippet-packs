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
