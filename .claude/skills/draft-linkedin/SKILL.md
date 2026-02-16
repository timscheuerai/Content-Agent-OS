---
name: draft-linkedin
description: Draft 3 LinkedIn post variations from research, ideas, or a topic. Saves to output/drafts/linkedin/.
argument-hint: [file-path or topic] [optional: #idea-number]
allowed-tools: Read, Write, Glob
---

# LinkedIn Draft Skill

Draft 3 LinkedIn post variations with different hook styles.

## Input

`$ARGUMENTS` — a file path (research or ideation file), a raw topic, or a file path with `#N` to select a specific idea (e.g., `output/ideas/2026-02-14-ai-agents.md #3`).

## Instructions

1. **Parse input**:
   - If contains `#` followed by a number → extract the idea number and file path
   - If contains `/` or `.md` → read the file
   - Otherwise → treat as a raw topic

2. **Read reference files**:
   - `reference/tone-guide.md` — for voice and style rules
   - `reference/linkedin-examples.md` — for real post examples to match

3. **If a specific idea number was given** (`#N`), extract that idea from the ideation file and use it as the basis. Otherwise, use the full source material.

4. **Generate 3 distinct variations**, each using a different hook approach:

   ```
   ## Variation 1: Story Hook

   [Full post text — 1,200–1,500 characters]

   **First comment**: [Suggested first comment text — for links or extra context]
   **Hashtags**: #tag1 #tag2 #tag3 #tag4 #tag5
   **Character count**: [exact count]

   ---

   ## Variation 2: Data / Insight Hook

   [Full post text — 1,200–1,500 characters]

   **First comment**: [Suggested first comment]
   **Hashtags**: #tag1 #tag2 #tag3
   **Character count**: [exact count]

   ---

   ## Variation 3: Contrarian / Question Hook

   [Full post text — 1,200–1,500 characters]

   **First comment**: [Suggested first comment]
   **Hashtags**: #tag1 #tag2 #tag3
   **Character count**: [exact count]
   ```

5. **LinkedIn rules to follow**:
   - 1,200–1,500 characters total (not words) — count carefully
   - Hook must be in the first 2 lines (visible before "see more")
   - Use line breaks liberally — one idea per line for scannability
   - End with a question or CTA to drive comments
   - 3–5 hashtags at the end
   - NO links in the post body (kills reach)
   - Links go in the first comment suggestion

6. **Write the output** to `output/drafts/linkedin/YYYY-MM-DD-{slug}.md`.

7. **Include YAML frontmatter**:
   ```yaml
   ---
   title: "LinkedIn Draft: [Topic]"
   date: YYYY-MM-DD
   type: draft
   platform: linkedin
   topic: "[topic keyword]"
   tags:
     - linkedin
     - [relevant tags]
   status: draft
   source_command: "/draft-linkedin"
   source_file: "[input file path]"
   ---
   ```

8. **Update `pipeline.md`**: Append under `## Drafted`.

9. **Print the output path** and suggest next commands:
   ```
   Created: output/drafts/linkedin/YYYY-MM-DD-{slug}.md

   Next:
     /refine output/drafts/linkedin/YYYY-MM-DD-{slug}.md
     /repurpose output/drafts/linkedin/YYYY-MM-DD-{slug}.md x
   ```
