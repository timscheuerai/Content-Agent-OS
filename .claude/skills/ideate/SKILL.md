---
name: ideate
description: Generate 10 content ideas with hooks and angles from a research file or raw topic. Saves to output/ideas/.
argument-hint: [research-file-path or topic]
allowed-tools: Read, Write, Glob
---

# Ideation Skill

Generate 10 high-engagement content ideas from research or a topic.

## Input

`$ARGUMENTS` — either a file path to a research document (e.g., `output/research/2026-02-14-ai-agents.md`) or a raw topic string.

## Instructions

1. **Determine input type**:
   - If `$ARGUMENTS` contains `/` or ends in `.md` → treat as a file path, read the file
   - Otherwise → treat as a raw topic, use internal knowledge

2. **Read reference files** for tone and style:
   - `reference/tone-guide.md`
   - `reference/linkedin-examples.md`
   - `reference/x-examples.md`

3. **Incorporate performance insights** (optional enhancement):
   - Use Glob to check for files in `output/analytics/` and `output/inspiration/`
   - If recent analytics exist (< 7 days old), read the top-performing patterns and recommendations
   - If inspiration files exist for this topic, read them
   - Use these insights to bias idea generation toward hook types, content structures, and topics that the audience responds to
   - At least 3 of the 10 ideas should leverage a pattern from the performance data (if available) — mark these with **[Data-informed]**

4. **Generate exactly 10 content ideas**, each structured as:

   ```
   ### Idea N: [Working Title]

   **Hook**: [The opening line that grabs attention]
   **Angle**: [The specific perspective or take]
   **Key point**: [The core message in one sentence]
   **Platform fit**: LinkedIn | X | Both — [brief reasoning]
   **Content type**: hot take | how-to | story | data-driven | contrarian | listicle | prediction | confession
   ```

5. **Rank ideas** 1–10 by estimated engagement potential (1 = highest). Consider:
   - Hook strength
   - Shareability
   - Debate/comment potential
   - Originality of angle

6. **Write the output** to `output/ideas/YYYY-MM-DD-{slug}.md` using today's date and a slug derived from the topic.

7. **Include YAML frontmatter**:
   ```yaml
   ---
   title: "Ideas: [Topic]"
   date: YYYY-MM-DD
   type: ideation
   platform: cross-platform
   topic: "[topic keyword]"
   tags:
     - ideation
     - [relevant tags]
   status: draft
   source_command: "/ideate"
   source_file: "[input file path or empty]"
   ---
   ```

8. **Update `pipeline.md`**: Append `- [[output/ideas/YYYY-MM-DD-{slug}]]` under `## Ideas`.

9. **Print the output path** and suggest next commands:
   ```
   Created: output/ideas/YYYY-MM-DD-{slug}.md

   Next steps — pick an idea number:
     /draft-linkedin output/ideas/YYYY-MM-DD-{slug}.md #3
     /draft-x output/ideas/YYYY-MM-DD-{slug}.md #3
   ```
