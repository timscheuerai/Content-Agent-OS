# Setup Guide

Step-by-step guide to configuring Content Agent OS for your personal brand.

## Prerequisites

- **Claude Code** — Install from [docs.anthropic.com](https://docs.anthropic.com/en/docs/claude-code)
- **Node.js 18+** — Required for MCP servers (`npx`)
- **Python 3.8+** — Required for the analytics script
- **Obsidian** (optional) — For visual content management

## 1. API Keys

### Required

| Service | What it does | Get a key |
|---------|-------------|-----------|
| Exa | Web search and content extraction | [exa.ai](https://exa.ai) |
| xAI (Grok) | X/Twitter search and trending topics | [x.ai](https://x.ai) |

### Optional

| Service | What it does | Get a key |
|---------|-------------|-----------|
| Unipile | LinkedIn analytics, post search, publishing | [unipile.com](https://unipile.com) |

### Configure your keys

```bash
cp .env.example .env
```

Edit `.env` and paste your keys:

```
EXA_API_KEY=your_exa_key_here
XAI_API_KEY=your_xai_key_here

# Optional — for LinkedIn analytics
UNIPILE_API_KEY=your_unipile_key
UNIPILE_BASE_URL=https://api.unipile.com
UNIPILE_ACCOUNT_ID=your_account_id
UNIPILE_LINKEDIN_ID=your_linkedin_id
```

## 2. Personalize Your Voice

This is the most important step. The content agent reads these files before every draft.

### `reference/tone-guide.md`

Open the file and replace all `[PLACEHOLDERS]`:

1. **Core Identity** — Who you are, what you're building, your vibe
2. **Writing Style** — Already filled with good defaults, adjust if needed
3. **Do / Don't** — Add your own rules for what feels on-brand vs off-brand
4. **Hook Styles** — After a few weeks of posting, rank your hooks by real performance
5. **Verbal Tics** — List words/phrases that make your content sound like *you*
6. **Emotional Range** — Which registers do you naturally operate in?

**Tip**: Read 10 of your own posts and note the patterns. What words do you repeat? How do you start sentences? That's your voice.

### `reference/linkedin-examples.md`

1. Pull your top 5-10 LinkedIn posts (by impressions or engagement)
2. Paste each into the template format with the ` ``` ` code blocks
3. Add a **"Why this works"** analysis below each — the agent uses this to learn your patterns
4. Update the **Pattern Summary** section at the bottom

**Tip**: Use `/analyze-performance` (if you have Unipile) to automatically pull your metrics.

### `reference/x-examples.md`

Same process for tweets and threads. If you don't post on X yet, the template examples are a good starting point — just adjust the voice to match your tone guide.

## 3. Install Python Dependencies

Only needed if you want to use the analytics script:

```bash
pip install requests
```

## 4. Verify MCP Servers

The `.mcp.json` file configures three MCP servers. Claude Code reads this automatically.

To test that everything works, start Claude Code in the project directory:

```bash
cd Content-Agent-OS
claude
```

Then try:

```
/research "any topic"
```

If you see research output, everything is connected.

## 5. Open in Obsidian (Optional)

The vault config ships with the repo (`.obsidian/`), so it opens **pre-configured** — graph view,
backlinks, tags, search, and Bases are already on. No plugin setup needed.

1. Open Obsidian
2. "Open folder as vault" → select the `Content-Agent-OS` directory
3. You'll see `pipeline.md` as your content tracker; the **graph view** colour-codes notes by stage
   (research / ideas / drafts / refined / reference)
4. All output files are linked with `[[wikilinks]]`; new attachments land in `attachments/`

> Want a drag-and-drop Kanban over your pipeline? Install the community plugin **Base Board**
> (Settings → Community plugins) — it builds a board from the `status` frontmatter on your output
> files. It's optional and left uninstalled so this repo ships no third-party plugin code.

## 6. Local search with qmd (Optional)

For fast semantic + keyword search over everything you've written — and so agents can search your
back catalogue via `mcp__qmd__*`:

```bash
./scripts/qmd-setup.sh
```

First run installs [`qmd`](https://www.npmjs.com/package/@tobilu/qmd) and downloads ~2GB of models
(cached). It registers collections over `output/` and `reference/`, embeds them, and installs a
post-commit hook that re-indexes automatically. Then:

```bash
qmd query "hooks that landed for AI tooling posts"
```

## Content Workflow

### Basic flow

```
/research "topic"           → output/research/YYYY-MM-DD-slug.md
/ideate path/to/research.md → output/ideas/YYYY-MM-DD-slug.md
/draft-linkedin path/to/ideas.md → output/drafts/linkedin/YYYY-MM-DD-slug.md
/refine path/to/draft.md    → output/refined/YYYY-MM-DD-slug.md
```

### Quick content (skip research)

```
/draft-linkedin "topic or idea"    → generates directly from a topic
/hooks "topic"                     → prints 10 hooks to the conversation
```

### Cross-platform

```
/repurpose path/to/linkedin-draft.md    → converts to X thread or vice versa
```

### Analytics loop

```
/analyze-performance    → pulls your LinkedIn metrics
/find-inspo "niche"     → finds viral posts in your space
```

## Tips

- **Chain commands**: Each skill prints its output path so you can pass it to the next command
- **Pipeline tracking**: Check `pipeline.md` to see what stage each piece is at
- **Iterate**: Use `/refine` multiple times — it scores on 5 dimensions and improves each pass
- **Batch research**: Do 3-5 `/research` sessions on Monday, then `/ideate` and `/draft` throughout the week
- **Update your examples**: After a post performs well, add it to `reference/linkedin-examples.md` with analysis

## Troubleshooting

**"Missing credentials" error**: Check that `.env` has your API keys and that the variable names match `.env.example`.

**MCP server not connecting**: Make sure `npx` and `uvx` are available in your PATH. Try running `npx grok-search-mcp` directly to test.

**No research results**: Exa and Grok have rate limits on free tiers. Check your API dashboard for usage.

**Content doesn't match my voice**: The more specific your `tone-guide.md` and `linkedin-examples.md`, the better the output. Add more examples and more detailed "Why this works" annotations.
