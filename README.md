---
title: "Lenny's Newsletter and Podcast Content"
---

# Lenny's Newsletter and Podcast Content

This archive contains cleaned, AI-friendly Markdown versions of Lenny Rachitsky's newsletter posts and podcast transcripts.

## Contents

- **356 newsletter posts** in `newsletters/`
- **308 podcast transcripts** in `podcasts/`
- **`index.json`** — machine-readable index of all content

## What's Included

**Newsletters:** Original written newsletter posts (excludes podcast episode posts, "How I AI" episodes, and "Community Wisdom" posts since those are separate content types).

**Podcasts:** Full transcripts of Lenny's Podcast episodes with ad reads removed.

## File Format

Every file uses YAML frontmatter with metadata:

```yaml
---
title: "Post Title"
date: "2024-01-15"
type: newsletter   # or: podcast
---
```

## Using with AI

This archive is designed for use with AI tools. You can:

1. **Download the zip** and point your AI tool at the folder
2. **Use the MCP server** to query content programmatically
3. **Load individual files** into your AI tool's context

## MCP Server

The `mcp-server/` directory contains a Python MCP server you can plug into Claude Desktop, Claude Code, or any MCP-compatible client. See `mcp-server/README.md` for setup instructions.

## Index

`index.json` contains a structured list of all content with metadata, making it easy to programmatically find and filter posts.

## License

This archive is for paid subscribers only. You're free to use it with AI tools, train personal models, and build non-commercial projects on top of it. Don't redistribute the raw content or use it commercially. See [LICENSE.md](LICENSE.md) for full details.
