---
name: hooks
description: Generate 10 attention-grabbing hooks for any topic. Prints to conversation, does not save a file.
argument-hint: [topic] [optional: linkedin|x]
allowed-tools: Read
---

# Hook Generator Skill

Generate 10 hooks for a topic, optimized for a specific platform or both.

## Input

`$ARGUMENTS` — the topic, optionally followed by a platform (`linkedin` or `x`).

Examples:
- `/hooks AI agent workflows`
- `/hooks AI agent workflows linkedin`
- `/hooks remote work productivity x`

## Instructions

1. **Parse input**: Extract the topic and optional platform from `$ARGUMENTS`. If the last word is `linkedin` or `x`, treat it as the platform filter. Otherwise, generate hooks for both platforms.

2. **Read reference files** for the target platform(s):
   - `reference/linkedin-examples.md` (if linkedin or both)
   - `reference/x-examples.md` (if x or both)

3. **Generate exactly 10 hooks**, each using a different technique:

   | # | Hook Type | Description |
   |---|-----------|-------------|
   | 1 | Contrarian | Challenges a common belief |
   | 2 | Statistical | Leads with a surprising number |
   | 3 | Story | Opens with a micro-narrative ("Last week I...") |
   | 4 | Question | Poses a thought-provoking question |
   | 5 | Bold claim | Makes a strong assertion |
   | 6 | How-to | Promises a specific outcome ("How to X in Y") |
   | 7 | Listicle | Signals structured value ("5 things I learned...") |
   | 8 | Confession | Vulnerability-based ("I used to think...") |
   | 9 | Prediction | Forward-looking ("By 2027...") |
   | 10 | Comparison | Creates contrast ("Most people X. Top performers Y.") |

4. **For each hook, output**:

   ```
   N. [Hook text]
      Type: [hook type]
      Platform: LinkedIn | X | Both
      Engagement lever: curiosity | controversy | value | relatability
   ```

5. **If a platform was specified**, optimize all hooks for that platform's constraints:
   - LinkedIn: can be 1–2 lines, must work before "see more" cutoff
   - X: must be under 280 characters, punchy and standalone

6. **Do NOT save to a file** — print directly to the conversation. This is a lightweight utility.
