---
name: refine
description: Score a content draft on 5 dimensions and produce an improved version. Saves to output/refined/.
argument-hint: [draft-file-path] [optional: focus-area]
allowed-tools: Read, Write, Glob
---

# Refine Skill

Score a draft on multiple dimensions and produce a better version.

## Input

`$ARGUMENTS` — path to a draft file, optionally followed by a focus area.

Examples:
- `/refine output/drafts/linkedin/2026-02-14-ai-agents.md`
- `/refine output/drafts/x/2026-02-14-ai-agents.md hook`
- `/refine output/drafts/linkedin/2026-02-14-ai-agents.md clarity`

Focus areas: `hook` | `clarity` | `engagement` | `platform` | `authenticity`

## Instructions

1. **Read the draft file** from the provided path.

2. **Detect the platform** from the file's frontmatter `platform` field.

3. **Read the appropriate reference files**:
   - `reference/tone-guide.md`
   - `reference/linkedin-examples.md` (if LinkedIn)
   - `reference/x-examples.md` (if X)

4. **Score the draft** on 5 dimensions (1–10 scale):

   ```
   ## Scorecard

   | Dimension | Score | Assessment |
   |-----------|-------|------------|
   | Hook strength | N/10 | [Does the first line demand attention?] |
   | Clarity | N/10 | [Is the message crystal clear? No confusion?] |
   | Engagement potential | N/10 | [Will people comment, share, or like?] |
   | Platform fit | N/10 | [Does it follow platform best practices?] |
   | Authenticity | N/10 | [Does it match the voice in reference examples?] |

   **Overall**: N.N/10
   **Priority improvement**: [which dimension needs the most work]
   ```

5. **If a focus area was specified**, weight that dimension heavily in the revision.

6. **Produce an improved version** of the full content. After each significant change, add an inline comment explaining why:
   ```
   [improved text here] <!-- CHANGED: reason for this change -->
   ```

7. **Write a change summary** at the end:
   ```
   ## Changes Made

   1. [What changed and why]
   2. [What changed and why]
   3. ...
   ```

8. **Write the output** to `output/refined/YYYY-MM-DD-{slug}-v2.md`. If a v2 already exists, use v3, etc.

9. **Include YAML frontmatter**:
   ```yaml
   ---
   title: "Refined: [Original title]"
   date: YYYY-MM-DD
   type: refined
   platform: [same as original]
   topic: "[same as original]"
   tags:
     - refined
     - [original tags]
   status: review
   source_command: "/refine"
   source_file: "[path to original draft]"
   ---
   ```

10. **Update `pipeline.md`**: Append under `## In Review`.

11. **Print the output path**:
    ```
    Created: output/refined/YYYY-MM-DD-{slug}-v2.md
    Score: N.N/10 → [estimated new score after improvements]
    ```
