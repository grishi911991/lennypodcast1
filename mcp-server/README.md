# Lenny's Newsletter Archive — MCP Server

A simple MCP (Model Context Protocol) server that gives AI tools access to Lenny's newsletter and podcast archive.

## Setup

### 1. Install dependencies

```bash
pip install mcp
```

### 2. Configure your AI tool

Add this to your MCP client configuration (e.g., Claude Desktop's `claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "lennys-archive": {
      "command": "python",
      "args": ["path/to/mcp-server/server.py", "--archive-dir", "path/to/lennys-newsletter-archive"]
    }
  }
}
```

Replace the paths with the actual locations on your machine.

## Available Tools

### `list_content`
Browse available posts and transcripts with optional filtering by type and audience.

### `read_content`
Read the full markdown of any post or transcript by filename.

### `search_content`
Search across all content by keyword or phrase. Returns matching entries with context snippets.

## Example Queries

Once connected, you can ask your AI tool things like:

- "What has Lenny written about product-market fit?"
- "Show me all podcast transcripts"
- "Find posts about hiring product managers"
- "Read the April Dunford podcast episode"
