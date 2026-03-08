---
title: "Lenny's Data Full Archive"
---

# Lenny's Data Full Archive

This repo is the private full archive for paid subscribers.

It should contain:
- `index.json`
- `newsletters/`
- `podcasts/`
- `README.md`
- `LICENSE.md`

It should not contain:
- conversion scripts
- ZIP build/upload tooling
- MCP server code
- access app code

## Sister Repos

- `lennys-newsletterpodcastdata-tools`: archive generation, enrichment, ZIP packaging, MCP server
- `lennys-newsletterpodcastdata-access`: subscriber access app
- `lennys-newsletterpodcastdata`: public starter sample repo

## Contents

- **356 newsletter posts** in `newsletters/`
- **308 podcast transcripts** in `podcasts/`
- **`index.json`** — machine-readable source of truth for AI/navigation

## index.json

`index.json` uses the rich split schema:

```json
{
  "schema_version": "2.0",
  "generated_at": "2026-03-05T00:00:00+00:00",
  "podcasts": [],
  "newsletters": []
}
```

Each entry includes metadata such as:
- `title`
- `date`
- `filename`
- `summary`
- `tags`
- `word_count`
- `guest` for podcasts when available

## File Format

Every markdown file includes YAML frontmatter with archive metadata, including:

```yaml
---
title: "How to Build AI Product Sense"
date: "2025-02-10"
type: "newsletter"
summary: "A practical guide to building product intuition for AI-native workflows."
tags: ["ai", "product-management", "strategy"]
word_count: 2144
---
```

## License

This archive is for paid subscribers only. See `LICENSE.md` for the full license.

## Dataset release workflow

The public starter repo, paid ZIP, and starter ZIP are all released from this archive via:

- `.github/workflows/publish-public-starter.yml`

That workflow checks out:

- `lennys-newsletterpodcastdata-all`
- `lennys-newsletterpodcastdata-tools`
- `lennys-newsletterpodcastdata`

It performs four release actions:

- builds the paid and starter ZIP bundles
- uploads both ZIPs to Railway Storage
- refreshes and pushes the public starter repo snapshot
- records the release in `RELEASES.md`

Required repo secrets in `lennys-newsletterpodcastdata-all`:

- `STARTER_REPO_PUSH_TOKEN`
  - read access to `lennys-newsletterpodcastdata-tools`
  - write access to `lennys-newsletterpodcastdata`
- `ZIP_BUCKET_ENDPOINT`
- `ZIP_BUCKET_NAME`
- `ZIP_BUCKET_ACCESS_KEY_ID`
- `ZIP_BUCKET_SECRET_ACCESS_KEY`
