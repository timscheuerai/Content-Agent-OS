---
name: research
description: Deep topic research using Exa (web) and Grok (X/Twitter). Saves a structured research document to output/research/.
argument-hint: [topic to research]
allowed-tools: Read, Write, Glob, Grep, Bash, WebSearch, WebFetch
---

# Research Skill

You are performing deep research on a topic to fuel content creation.

## Input

Topic: $ARGUMENTS

## Instructions

1. **Read the tone guide** at `reference/tone-guide.md` to understand the user's voice (if it exists and has content).

2. **Run 3–5 Exa searches** with different angles on the topic:
   - Broad overview search
   - Recent news/developments (filter to last 30 days if possible)
   - Expert opinions and thought leadership
   - Contrarian or unconventional takes
   - Statistics, data points, and studies

3. **Run a Grok search** for X/Twitter discourse on the topic:
   - Search for tweets and threads discussing `$ARGUMENTS`
   - Look for viral takes, debates, and trending angles
   - Note any influential voices or handles discussing this

4. **Check for LinkedIn performance data** (optional enhancement):
   - Use Glob to look for the most recent file in `output/analytics/`
   - If one exists and is less than 7 days old, read it
   - Note which topics and hook types have historically performed well
   - Use this to weight research toward angles that are both novel AND likely to perform

5. **Supplement with WebSearch** if there are gaps in coverage.

6. **Synthesize everything** into a structured research document with these sections:

   ### Key Findings
   5–7 bullet points summarizing the most important insights.

   ### Detailed Analysis
   Organized by subtopic. 2–3 paragraphs per subtopic.

   ### Statistics & Data Points
   Quotable numbers with source attribution.

   ### Expert Opinions & Quotes
   Attributed quotes from credible sources.

   ### X / Twitter Discourse
   What people are saying on X. Include notable takes, debates, and sentiment.

   ### Unique Angles
   What most content on this topic misses. Contrarian views. Underexplored subtopics.

   ### Content Hooks
   5–10 potential hooks or angles that could make strong social posts.

   ### Sources
   Full URL list for every source used.

7. **Write the output** to `output/research/YYYY-MM-DD-{slug}.md` where:
   - `YYYY-MM-DD` is today's date
   - `{slug}` is a 3–5 word lowercase hyphenated version of the topic

8. **Include YAML frontmatter**:
   ```yaml
   ---
   title: "Research: [Topic]"
   date: YYYY-MM-DD
   type: research
   platform: n/a
   topic: "[topic keyword]"
   tags:
     - research
     - [relevant tags]
   status: draft
   source_command: "/research"
   source_file: ""
   ---
   ```

9. **Update `pipeline.md`**: Append `- [[output/research/YYYY-MM-DD-{slug}]]` under the `## Research` section.

10. **Print the output path** and suggest the next command:
   ```
   Created: output/research/YYYY-MM-DD-{slug}.md
   Next: /ideate output/research/YYYY-MM-DD-{slug}.md
   ```
