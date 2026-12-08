# AI Prompt Engineering & Code Review Snippets for Mac

13 structured system and workflow prompts for Claude, ChatGPT, Cursor, and browser assistants. Expand your best instructions around {clipboard} in one /keyword instead of retyping context.

- **Audience:** Developers, founders, and knowledge workers using Claude, ChatGPT, Cursor, and browser AI tools on Mac
- **1-Click Import into Slashtype:** [Import all 13 shortcuts](https://slashtype.co/app/import?pack=ai-prompts-claude-chatgpt)
- **Interactive Web Preview:** [slashtype.co/snippet-packs/ai-prompts-claude-chatgpt](https://slashtype.co/snippet-packs/ai-prompts-claude-chatgpt)
- **Migrate from TextExpander / Alfred / Raycast / Espanso:** [Browser CSV Importer & Savings Calculator](https://slashtype.co/import-snippets)
- **Plans:** Free for 20 snippets on 1 Mac | [$39 once for life (5 Macs)](https://slashtype.co/pricing) | [$240/yr flat Team (up to 25 Macs)](https://slashtype.co/teams)

## Included Files
- `raycast.json` (Raycast & Slashtype JSON)
- `espanso.yml` (Espanso YAML)
- `textexpander.csv` (TextExpander & aText CSV)

## Shortcuts

| Keyword | Name | Preview |
| --- | --- | --- |
| `/review` | Strict code review prompt | Review the code below for real bugs, race conditions, security flaws, edge cases, and regressions. Skip style nitpicks;  |
| `/bugfix` | Root-cause bug diagnosis | Trace the root cause of this failure (do not propose a band-aid or try/catch mask). Explain why it fails, what invariant |
| `/refactor` | Behavior-preserving refactor | Refactor the code below to simplify control flow, eliminate duplication, and keep strict type safety without changing ex |
| `/tests` | High-signal unit test generator | Write focused unit tests for the code below covering the happy path, boundary inputs, error handling, and regression edg |
| `/sqlopt` | Postgres / SQL query optimization | Analyze this SQL query for full table scans, N+1 patterns, lock contention, and missing composite indexes. Provide the o |
| `/summarize` | Executive summary without fluff | Summarize the text below into: (1) core outcome in one sentence, (2) key facts and numbers, and (3) open decisions or ac |
| `/rewrite` | Tighten prose to plain English | Rewrite the draft below so it is direct, clear, and natural. Cut jargon, hedging, and filler sentences while keeping eve |
| `/prd` | One-page feature spec / PRD | Draft a concise 1-page engineering spec for: {cursor}  Include: 1. Problem & user evidence 2. Non-goals 3. User flow & e |
| `/threatmodel` | Security threat model check | Run a security review on this design or endpoint: check authentication, authorization/IDOR, input validation, rate limit |
| `/regex` | Build and explain regex | Write a clean, non-catastrophic regular expression for: {cursor}  Show matching examples, rejected edge cases, and a bri |
| `/commitmsg` | Conventional commit message from diff | Write a concise git commit subject (imperative, <=72 chars) and short body explaining WHY this change was made from the  |
| `/explain` | Explain unfamiliar codebase module | Explain how this code works: its inputs, state transitions, external side effects, and any non-obvious invariants a main |
| `/jsonschema` | Strict JSON Schema output contract | Return ONLY valid JSON matching a strict JSON Schema for: {cursor}  Include required fields, explicit types, `additional |
