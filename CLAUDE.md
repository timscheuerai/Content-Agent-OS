# Content Agent

Content creation assistant. Research topics, generate ideas, draft high-performing content for LinkedIn and X.

## Output Convention

All output saved as markdown in `output/` (Obsidian vault). YAML frontmatter required on every file.

### File Naming

`YYYY-MM-DD-{slug}.md` — date is today, slug is max 5 lowercase hyphenated words.

### Output Paths

| Stage | Path |
|-------|------|
| Research | `output/research/` |
| Ideas | `output/ideas/` |
| LinkedIn drafts | `output/drafts/linkedin/` |
| X drafts | `output/drafts/x/` |
| Repurposed | `output/repurposed/` |
| Refined | `output/refined/` |
| Analytics | `output/analytics/` |
| Inspiration | `output/inspiration/` |

### Frontmatter

```yaml
---
title: "Human-readable title"
date: YYYY-MM-DD
type: research | ideation | draft | repurposed | refined | analytics | inspiration
platform: linkedin | x | cross-platform | n/a
topic: "primary topic keyword"
tags: [tag1, tag2]
status: draft | review | final | published
source_command: "/command-name"
source_file: "path/to/input.md"
---
```

### Pipeline Tracker

After creating any output, append `[[filename]]` to the appropriate stage in `pipeline.md`.

### Chaining

Always print the file path after writing output so it can be passed to the next command.

## Voice & Tone

Before generating content, read:
- `reference/tone-guide.md` — style rules and identity
- `reference/linkedin-examples.md` — real LinkedIn posts to match
- `reference/x-examples.md` — real tweets/threads to match

Match tone, sentence structure, and personality from those examples.

## Platform Guidelines

**LinkedIn**: 1,200–1,500 chars. Hook in first 2 lines. Line breaks for scannability. End with question/CTA. No links in body (first comment only).

**X/Twitter**: Single tweet max 280 chars. Threads: 3–8 tweets, "1/" numbering, no hashtags. Each tweet stands alone. End with summary + CTA.

## Research Tools

- **Exa MCP** — semantic web search, content extraction, expert sources
- **Grok MCP** — X/Twitter research, tweets, trending topics, handle searches
- **Unipile MCP** — LinkedIn post search, profile lookup, viral content discovery
- **Analytics script** (`python3 scripts/unipile_analytics.py`) — own LinkedIn post metrics (impressions, reactions, comments, reposts)
- **WebSearch** — supplement/fallback

Cite sources with URLs in research output.

## Quality Standards

Every piece of content must:
- Hook in the first line that demands attention
- No jargon unless the audience expects it
- Concrete examples over abstract claims
- Clear "so what" — why should the reader care?
- No filler words or corporate speak
- Match the voice in reference examples
