---
name: draft-x
description: Draft tweets and threads from research, ideas, or a topic. Saves to output/drafts/x/.
argument-hint: [file-path or topic] [optional: #idea-number]
allowed-tools: Read, Write, Glob
---

# X / Twitter Draft Skill

Draft standalone tweets and threads for X.

## Input

`$ARGUMENTS` — a file path (research or ideation file), a raw topic, or a file path with `#N` to select a specific idea.

## Instructions

1. **Parse input** (same as /draft-linkedin):
   - `#N` → extract idea number + file path
   - Contains `/` or `.md` → read the file
   - Otherwise → raw topic

2. **Read reference files**:
   - `reference/tone-guide.md`
   - `reference/x-examples.md`

3. **If a specific idea number was given**, extract and use that idea.

4. **Generate 4 pieces of content**:

   ```
   ## Standalone Tweet 1

   [Tweet text]

   **Characters**: [exact count — must be ≤ 280]
   **Hook type**: [contrarian | data | question | bold claim]

   ---

   ## Standalone Tweet 2

   [Tweet text]

   **Characters**: [exact count — must be ≤ 280]
   **Hook type**: [different from tweet 1]

   ---

   ## Thread 1: [Thread title]

   1/ [Hook tweet — must stand alone as compelling]

   2/ [Build the argument]

   3/ [Evidence or example]

   4/ [Key insight]

   5/ [Summary + CTA]

   **Thread length**: [N] tweets
   **Structure**: [narrative | listicle | argument | case-study]

   ---

   ## Thread 2: [Thread title]

   1/ [Hook tweet — different angle from Thread 1]

   2/ [Continue...]

   ...

   **Thread length**: [N] tweets
   **Structure**: [different from Thread 1]
   ```

5. **X rules to follow**:
   - Standalone tweets: max 280 characters — count every character carefully
   - Threads: 3–8 tweets, first tweet is the hook
   - Use "1/" numbering format
   - Each tweet should stand alone but build on the narrative
   - NO hashtags in threads (hurts reach on X)
   - End thread with a summary + CTA tweet
   - Keep sentences short and punchy

6. **Write the output** to `output/drafts/x/YYYY-MM-DD-{slug}.md`.

7. **Include YAML frontmatter**:
   ```yaml
   ---
   title: "X Draft: [Topic]"
   date: YYYY-MM-DD
   type: draft
   platform: x
   topic: "[topic keyword]"
   tags:
     - x
     - [relevant tags]
   status: draft
   source_command: "/draft-x"
   source_file: "[input file path]"
   ---
   ```

8. **Update `pipeline.md`**: Append under `## Drafted`.

9. **Print the output path** and suggest next commands:
   ```
   Created: output/drafts/x/YYYY-MM-DD-{slug}.md

   Next:
     /refine output/drafts/x/YYYY-MM-DD-{slug}.md
     /repurpose output/drafts/x/YYYY-MM-DD-{slug}.md linkedin
   ```
