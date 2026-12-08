# Installing Slashtype Mac & Team Snippet Packs MCP Server

This is a hosted, public, read-only Streamable HTTP MCP server. Nothing needs to be cloned, built, or authenticated.

## Connection Details

- **URL:** `https://slashtype.co/api/mcp`
- **Transport:** Streamable HTTP (JSON-RPC 2.0)
- **Authentication:** None required (public read-only)
- **Official MCP Registry ID:** `co.slashtype/slashtype`

## Cline / Claude Desktop / Cursor MCP Config

Add the following entry to your MCP settings JSON:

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

## Verify Connection

Call the read-only `list_snippet_packs` tool with no arguments to confirm all 35 Mac and team snippet packs (436 shortcuts) are returned.
