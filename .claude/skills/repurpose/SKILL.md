---
name: repurpose
description: Convert existing content from one platform to another. Saves to output/repurposed/.
argument-hint: [source-file-path] [target-platform: linkedin|x]
allowed-tools: Read, Write, Glob
---

# Repurpose Skill

Take content written for one platform and adapt it for another.

## Input

`$ARGUMENTS` — source file path followed by the target platform.

Examples:
- `/repurpose output/drafts/linkedin/2026-02-14-ai-agents.md x`
- `/repurpose output/drafts/x/2026-02-14-ai-agents.md linkedin`

## Instructions

1. **Parse input**: First argument is the file path, second is the target platform (`linkedin` or `x`).

2. **Read the source file** and detect the original platform from frontmatter.

3. **Read the target platform's reference examples**:
   - `reference/linkedin-examples.md` (if targeting LinkedIn)
   - `reference/x-examples.md` (if targeting X)
   - `reference/tone-guide.md` (always)

4. **Transform the content** based on direction:

   ### LinkedIn → X
   - Extract the core message and compress it
   - Create 1 standalone tweet (≤ 280 chars) with the sharpest angle
   - Create 1 thread (4–6 tweets) that expands the narrative
   - Remove hashtags from thread body
   - Sharpen every sentence — X rewards brevity
   - Add 1/ numbering for threads

   ### X → LinkedIn
   - Expand the thread or tweet into a full post (1,200–1,500 chars)
   - Add line breaks for scannability
   - Develop the narrative with more context and examples
   - Add a CTA or question at the end
   - Add 3–5 relevant hashtags
   - Suggest a first comment (for links or context)

5. **Write the output** to `output/repurposed/YYYY-MM-DD-{slug}-{target}.md` where `{target}` is `linkedin` or `x`.

6. **Include YAML frontmatter**:
   ```yaml
   ---
   title: "Repurposed: [Original title] → [Target platform]"
   date: YYYY-MM-DD
   type: repurposed
   platform: [target platform]
   topic: "[same as original]"
   tags:
     - repurposed
     - [original tags]
   status: draft
   source_command: "/repurpose"
   source_file: "[path to source file]"
   ---
   ```

7. **Update `pipeline.md`**: Append under `## Drafted`.

8. **Print the output path**:
   ```
   Created: output/repurposed/YYYY-MM-DD-{slug}-{target}.md
   Source: [original file path] ([original platform])
   Target: [target platform]

   Next: /refine output/repurposed/YYYY-MM-DD-{slug}-{target}.md
   ```
