# Content Agent OS

An open-source content creation system powered by [Claude Code](https://docs.anthropic.com/en/docs/claude-code). Research topics, generate ideas, and draft high-performing content for LinkedIn and X — all from your terminal.

Built as an [Obsidian](https://obsidian.md) vault so every piece of content is a linked markdown file you own. The vault is **pre-configured out of the box** — open the folder in Obsidian and graph view, backlinks, tags, search, and Bases just work (no plugin setup). Optional [qmd](https://www.npmjs.com/package/@tobilu/qmd) local search indexes your whole back catalogue for the terminal and for agents.

## How It Works

```
/research "AI code editors 2026"
    ↓
/ideate output/research/2026-01-15-ai-code-editors.md
    ↓
/draft-linkedin output/ideas/2026-01-15-ai-code-editors.md
    ↓
/refine output/drafts/linkedin/2026-01-15-ai-coding-tools.md
    ↓
Publish
```

Each command is a Claude Code **skill** (slash command) that reads your voice guide, researches the web, and produces markdown files with YAML frontmatter. Files link together through a pipeline tracker (`pipeline.md`) so you always know what stage each piece is at.

## Skills

| Command | What it does |
|---------|-------------|
| `/research` | Deep-dive research on any topic using Exa (web) and Grok (X/Twitter). Saves structured notes with sources. |
| `/ideate` | Generate 10 content ideas with hooks and angles from a research file or raw topic. |
| `/draft-linkedin` | Draft 3 LinkedIn post variations matching your voice. |
| `/draft-x` | Draft tweets and threads matching your voice. |
| `/hooks` | Generate 10 attention-grabbing hooks for any topic. |
| `/refine` | Score a draft on 5 dimensions and produce an improved version. |
| `/repurpose` | Convert content from one platform to another. |
| `/find-inspo` | Find viral/high-performing posts in a niche and analyze what makes them work. |
| `/analyze-performance` | Pull your own LinkedIn post analytics and identify patterns. |

## Content Pipeline

```
Research → Ideas → Draft → Refine → Review → Publish → Analyze
```

Every file flows through `pipeline.md` which acts as a kanban board in Obsidian. Skills auto-append links to the right stage after creating output.

## Project Structure

```
.
├── CLAUDE.md                    # System prompt — content agent instructions
├── pipeline.md                  # Kanban-style content tracker
├── .mcp.json                    # MCP server configuration
├── .obsidian/                   # Pre-configured Obsidian vault (graph, backlinks, search, Bases)
├── .claude/skills/              # 9 slash command definitions
│   ├── research/SKILL.md
│   ├── ideate/SKILL.md
│   ├── draft-linkedin/SKILL.md
│   ├── draft-x/SKILL.md
│   ├── hooks/SKILL.md
│   ├── refine/SKILL.md
│   ├── repurpose/SKILL.md
│   ├── find-inspo/SKILL.md
│   └── analyze-performance/SKILL.md
├── reference/                   # Your voice & examples (customize these)
│   ├── tone-guide.md
│   ├── linkedin-examples.md
│   └── x-examples.md
├── scripts/
│   ├── unipile_analytics.py     # LinkedIn analytics via Unipile API
│   ├── qmd-setup.sh             # optional: local semantic search over your content
│   └── qmd-refresh.sh           # re-index helper (auto-run by a post-commit hook)
├── attachments/                 # Pasted images/files (Obsidian attachment folder)
└── output/                      # Generated content (Obsidian vault)
    ├── research/
    ├── ideas/
    ├── drafts/linkedin/
    ├── drafts/x/
    ├── refined/
    ├── repurposed/
    ├── analytics/
    ├── inspiration/
    └── examples/                # Sample outputs to show the format
```

## Quick Start

### Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) installed
- API keys for research tools (see below)
- [Obsidian](https://obsidian.md) (optional, for visual pipeline management)

### 1. Clone and configure

```bash
git clone https://github.com/timscheuerai/Content-Agent-OS.git
cd Content-Agent-OS

# Copy env template and add your API keys
cp .env.example .env
```

### 2. Add your API keys to `.env`

```
EXA_API_KEY=your_exa_key
XAI_API_KEY=your_xai_key
```

The Unipile keys are optional — only needed for `/analyze-performance` and `/find-inspo`.

### 3. Customize your voice

Edit these three files with your own identity, style, and examples:

- `reference/tone-guide.md` — your writing voice, verbal tics, hook patterns
- `reference/linkedin-examples.md` — your real top-performing posts
- `reference/x-examples.md` — your tweet style and thread patterns

See `SETUP.md` for a detailed walkthrough.

### 4. Start creating

```bash
cd Content-Agent-OS
claude

# Then in Claude Code:
/research "your topic here"
```

## MCP Servers

The content agent uses three MCP (Model Context Protocol) servers for research:

| Server | Purpose | Required? |
|--------|---------|-----------|
| [Exa](https://exa.ai) | Semantic web search, content extraction | Yes |
| [Grok Search](https://x.ai) | X/Twitter search, trending topics | Yes |
| [Unipile](https://unipile.com) | LinkedIn post search, own analytics | Optional |

All configured in `.mcp.json` with environment variable references. No secrets in the repo.

## Customization

This system is designed to be forked and personalized. The three files in `reference/` are the only ones you need to edit to make it yours:

1. **Tone guide** — Define your identity, writing style, dos/don'ts, emotional range
2. **LinkedIn examples** — Paste your top posts with performance annotations
3. **X examples** — Your tweet and thread style

The skills, pipeline, and output structure work out of the box. See `SETUP.md` for the full customization guide.

## Platform Guidelines

**LinkedIn**: 1,200-1,500 chars. Hook in first 2 lines. Line breaks for scannability. End with question/CTA. No links in body.

**X/Twitter**: Single tweet max 280 chars. Threads: 3-8 tweets, "1/" numbering, no hashtags. Each tweet stands alone.

## License

MIT — see [LICENSE](LICENSE).
