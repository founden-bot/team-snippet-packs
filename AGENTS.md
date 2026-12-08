# AGENTS.md - Slashtype Mac & Team Snippet Packs

Machine-readable guide for AI coding agents, MCP clients, and developer tools integrating Slashtype.

## Remote MCP Server (Public Read-Only, No Auth)

- **Endpoint:** `https://slashtype.co/api/mcp`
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

## Exposed MCP Tools (5)

1. `list_snippet_packs` - Browse all 35 role and workflow snippet packs (436 shortcuts) by category or keyword.
2. `get_snippet_pack` - Retrieve any pack in Slashtype JSON, Raycast JSON, Espanso YAML, TextExpander CSV, aText CSV, or Markdown.
3. `search_snippets` - Full-text search across all 436 shortcuts and triggers.
4. `convert_snippets` - Convert snippet exports between TextExpander CSV, Raycast JSON, Espanso YAML, aText CSV, and macOS plist with placeholder translation (`{date}`, `{clipboard}`, `{cursor}`).
5. `compare_mac_text_expanders` - Structured pricing, sync, and migration comparison across 13 macOS text expanders.

## Human Tools & Pricing

- **Browser CSV/JSON/YAML Snippet Importer (no login required):** https://slashtype.co/import-snippets
- **All 35 Free Snippet Packs (CC BY 4.0):** https://slashtype.co/snippet-packs
- **Native macOS App (Apple Developer ID notarized, ~470 KB Swift/AppKit):** https://slashtype.co/download/Slashtype.dmg
- **Pricing:** Free (20 snippets, 1 Mac) | Personal Lifetime ($39 once for life, up to 5 Macs) | Team ($240/yr flat for up to 25 Macs, https://slashtype.co/teams)
