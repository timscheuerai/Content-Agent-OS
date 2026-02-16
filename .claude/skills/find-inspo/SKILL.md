---
name: find-inspo
description: Find viral/high-performing LinkedIn posts in a niche, analyze what makes them work, and save inspiration notes. Saves to output/inspiration/.
argument-hint: [topic or niche to explore]
allowed-tools: Read, Write, Glob, Bash
---

# Find Inspiration Skill

Discover viral LinkedIn posts in a niche and break down what makes them work.

## Input

`$ARGUMENTS` — a topic or niche to explore (e.g., "AI agents", "startup fundraising", "developer productivity").

## Instructions

1. **Search LinkedIn for posts** using the Unipile MCP `search_posts` tool. Run 2–3 searches with different keyword angles on `$ARGUMENTS`:
   - Broad topic search
   - Specific subtopic or trending angle
   - Adjacent/related topic that the same audience cares about

2. **Collect the results**. For each post found, note:
   - Post text (full or substantial excerpt)
   - Author name and headline
   - Engagement signals (reactions, comments if available)
   - Post URL or ID

3. **Select the top 10 most engaging posts** based on available engagement data. If engagement metrics aren't returned by search, select based on quality signals: specificity, strong hooks, comment-worthy content.

4. **Analyze each post** for:
   - **Hook type**: What technique does the first line use? (story, data, question, contrarian, bold claim, confession, how-to)
   - **Structure**: How is the post organized? (narrative arc, list, problem→solution, question→answer, before→after)
   - **CTA**: How does it end? What drives comments?
   - **Length**: Approximate character count
   - **Emotional lever**: Curiosity, controversy, practical value, relatability, aspiration, fear, humor?
   - **Why it works**: 1–2 sentence analysis

5. **Synthesize cross-cutting patterns**:
   - Common hook techniques in high-performing posts on this topic
   - Structural patterns that appear repeatedly
   - CTAs that drive engagement
   - Content gaps — what angles are underrepresented?

6. **Generate 5 "steal-worthy" angles**: Specific content ideas inspired by (but NOT copying) the best posts found. Each should include:
   - A draft hook line
   - The angle/perspective
   - Why it would work (based on the patterns observed)

7. **Write output** to `output/inspiration/YYYY-MM-DD-{slug}-inspo.md` with frontmatter:
   ```yaml
   ---
   title: "Inspiration: [Topic]"
   date: YYYY-MM-DD
   type: inspiration
   platform: linkedin
   topic: "[topic keyword]"
   tags:
     - inspiration
     - [topic tags]
   status: draft
   source_command: "/find-inspo"
   source_file: ""
   ---
   ```

8. **Update `pipeline.md`**: Append `- [[YYYY-MM-DD-{slug}-inspo]]` under `## Inspiration`.

9. **Print output path** and suggest next commands:
   ```
   Created: output/inspiration/YYYY-MM-DD-{slug}-inspo.md

   Next:
     /ideate output/inspiration/YYYY-MM-DD-{slug}-inspo.md
     /draft-linkedin output/inspiration/YYYY-MM-DD-{slug}-inspo.md #N
   ```
