---
name: analyze-performance
description: Pull own LinkedIn post analytics, identify patterns in top-performing content, and save insights. Saves to output/analytics/.
argument-hint: [optional: --limit N] [optional: --topic filter-keyword]
allowed-tools: Read, Write, Glob, Grep, Bash
---

# Analyze Performance Skill

Pull your LinkedIn analytics and identify what's working.

## Input

`$ARGUMENTS` — optional flags:
- `--limit N` to control how many posts to fetch (default 30)
- `--topic keyword` to filter analysis to posts matching that keyword

## Instructions

1. **Fetch own posts** by running:
   ```
   python3 scripts/unipile_analytics.py my-posts --limit 30 --sort-by impressions
   ```
   Capture the full output.

2. **If `--topic` was specified**, also run sorted by reactions and comments to get a fuller picture:
   ```
   python3 scripts/unipile_analytics.py my-posts --limit 30 --sort-by reactions
   ```

3. **For the top 3 posts by impressions**, pull full details:
   ```
   python3 scripts/unipile_analytics.py post-detail <post_id>
   ```

4. **Analyze patterns** across all fetched posts:

   - **Hook analysis**: What opening lines correlate with high impressions? Categorize hooks by type (story, data, question, contrarian, bold claim, how-to).
   - **Topic performance**: Which topics get the most reactions vs. comments vs. reposts?
   - **Length patterns**: What character counts correlate with best performance?
   - **Structure patterns**: Do list posts, story posts, or insight posts perform differently?
   - **CTA effectiveness**: Which calls-to-action drive the most comments?
   - **Engagement ratio**: Calculate reactions-per-impression and comments-per-impression ratios.

5. **Generate an insights document** with these sections:

   ### Performance Summary
   Top-line numbers: total posts analyzed, average impressions, median reactions, best/worst performers.

   ### Top 5 Performers
   Each with: full text, metrics, hook type, why it worked.

   ### Pattern Analysis
   What the data reveals. Be specific with numbers.

   ### Hook Patterns
   Which hook types correlate with performance. Rank them.

   ### Actionable Recommendations
   5 concrete, specific recommendations for future content based on the data.

   ### Topics That Resonate
   Which topics consistently perform well and which underperform.

6. **Write output** to `output/analytics/YYYY-MM-DD-performance-insights.md` with frontmatter:
   ```yaml
   ---
   title: "Performance Analysis"
   date: YYYY-MM-DD
   type: analytics
   platform: linkedin
   topic: "performance analysis"
   tags:
     - analytics
     - performance
     - linkedin
   status: draft
   source_command: "/analyze-performance"
   source_file: ""
   ---
   ```

7. **Update `pipeline.md`**: Append `- [[YYYY-MM-DD-performance-insights]]` under `## Analytics`.

8. **Print output path** and suggest next commands:
   ```
   Created: output/analytics/YYYY-MM-DD-performance-insights.md

   Use these insights when creating content:
     /ideate [topic]  — will auto-incorporate performance data
     /find-inspo [topic]  — find viral posts in your top-performing niches
   ```
