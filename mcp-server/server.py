#!/usr/bin/env python3
"""
Lenny's Newsletter Archive MCP Server

A simple MCP server that lets AI tools browse and search
Lenny's newsletter and podcast archive.

Usage:
    python server.py [--archive-dir /path/to/lennys-newsletter-archive]

The server expects the archive directory to contain:
    - newsletters/*.md
    - podcasts/*.md
    - index.json
"""

import argparse
import json
import re
from pathlib import Path

from mcp.server.fastmcp import FastMCP

# Initialize server
mcp = FastMCP("lennys-archive", instructions="""
You have access to Lenny Rachitsky's newsletter and podcast archive.
Use list_content to browse available posts, search_content to find
specific topics, and read_content to get the full text of any post.
""")

# Archive path — will be set at startup
ARCHIVE_DIR: Path = None
INDEX: list = []


def load_index():
    """Load the index.json from the archive directory."""
    global INDEX
    index_path = ARCHIVE_DIR / "index.json"
    if index_path.exists():
        with open(index_path, 'r', encoding='utf-8') as f:
            INDEX = json.load(f)
    else:
        INDEX = []


@mcp.tool()
def list_content(
    content_type: str = "",
    limit: int = 50,
    offset: int = 0,
) -> str:
    """List available newsletter posts and podcast transcripts.

    Args:
        content_type: Filter by type: "newsletter", "podcast", or "" for all
        limit: Maximum number of results to return (default 50)
        offset: Number of results to skip (default 0, for pagination)

    Returns:
        JSON array of content entries with title, date, type, and filename
    """
    results = INDEX

    if content_type:
        results = [r for r in results if r.get('type') == content_type]

    total = len(results)
    results = results[offset:offset + limit]

    return json.dumps({
        "total": total,
        "offset": offset,
        "limit": limit,
        "results": results,
    }, indent=2)


@mcp.tool()
def read_content(filename: str) -> str:
    """Read the full markdown content of a specific post or transcript.

    Args:
        filename: The filename from list_content results (e.g. "newsletters/2024-01-15-post-title.md"
                  or "podcasts/guest-name.md")

    Returns:
        The full markdown content of the file
    """
    # Security: prevent path traversal
    clean_path = Path(filename)
    if '..' in clean_path.parts:
        return "Error: Invalid filename"

    file_path = ARCHIVE_DIR / clean_path
    if not file_path.exists():
        return f"Error: File not found: {filename}"

    if not file_path.is_relative_to(ARCHIVE_DIR):
        return "Error: Invalid filename"

    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()


@mcp.tool()
def search_content(
    query: str,
    content_type: str = "",
    limit: int = 20,
) -> str:
    """Search across all newsletter posts and podcast transcripts.

    Performs a case-insensitive text search across titles and file contents.

    Args:
        query: Search term or phrase to find
        content_type: Filter by type: "newsletter", "podcast", or "" for all
        limit: Maximum number of results (default 20)

    Returns:
        JSON array of matching entries with title, filename, and a snippet of matching context
    """
    results = []
    query_lower = query.lower()
    query_pattern = re.compile(re.escape(query), re.IGNORECASE)

    for entry in INDEX:
        if content_type and entry.get('type') != content_type:
            continue

        # Check title match
        title = entry.get('title', '')
        title_match = query_lower in title.lower()

        # Check file content
        file_path = ARCHIVE_DIR / entry['filename']
        snippet = ""
        content_match = False

        if file_path.exists():
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            match = query_pattern.search(content)
            if match:
                content_match = True
                # Extract snippet around match
                start = max(0, match.start() - 100)
                end = min(len(content), match.end() + 100)
                snippet = content[start:end].replace('\n', ' ').strip()
                if start > 0:
                    snippet = "..." + snippet
                if end < len(content):
                    snippet = snippet + "..."

        if title_match or content_match:
            result = {
                'title': title,
                'filename': entry['filename'],
                'type': entry.get('type', ''),
                'date': entry.get('date', ''),
            }
            if snippet:
                result['snippet'] = snippet
            results.append(result)

        if len(results) >= limit:
            break

    return json.dumps({
        "query": query,
        "total_results": len(results),
        "results": results,
    }, indent=2)


def main():
    global ARCHIVE_DIR

    parser = argparse.ArgumentParser(description="Lenny's Newsletter Archive MCP Server")
    parser.add_argument(
        '--archive-dir',
        type=str,
        default=None,
        help='Path to the lennys-newsletter-archive directory'
    )
    args = parser.parse_args()

    if args.archive_dir:
        ARCHIVE_DIR = Path(args.archive_dir)
    else:
        # Default: look for archive in same parent as mcp-server dir
        ARCHIVE_DIR = Path(__file__).parent.parent

    if not (ARCHIVE_DIR / "index.json").exists():
        print(f"Error: index.json not found in {ARCHIVE_DIR}")
        print("Please specify --archive-dir pointing to the archive directory")
        return

    load_index()
    print(f"Loaded {len(INDEX)} entries from archive at {ARCHIVE_DIR}")
    mcp.run(transport="stdio")


if __name__ == '__main__':
    main()
