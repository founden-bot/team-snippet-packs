# AI Prompt Engineering & Code Review Snippets for Mac

13 structured system and workflow prompts for Claude, ChatGPT, Cursor, and browser assistants. Expand your best instructions around {clipboard} in one /keyword instead of retyping context.

- **Audience:** Developers, founders, and knowledge workers using Claude, ChatGPT, Cursor, and browser AI tools on Mac
- **Live browser preview & 1-click import:** [Import into Slashtype](https://slashtype.co/app/import?pack=ai-prompts-claude-chatgpt) | [Preview on slashtype.co](https://slashtype.co/snippet-packs/ai-prompts-claude-chatgpt)
- **Files in this folder:** [`raycast.json`](./raycast.json), [`espanso.yml`](./espanso.yml), [`textexpander.csv`](./textexpander.csv)

## Shortcuts

### `/review` - Strict code review prompt
```text
Review the code below for real bugs, race conditions, security flaws, edge cases, and regressions. Skip style nitpicks; list only concrete defects with file/line context and the exact fix:

```
{clipboard}
```{cursor}
```

### `/bugfix` - Root-cause bug diagnosis
```text
Trace the root cause of this failure (do not propose a band-aid or try/catch mask). Explain why it fails, what invariant broke, and give the minimal structural fix:

Error / logs:
```
{clipboard}
```
Context: {cursor}
```

### `/refactor` - Behavior-preserving refactor
```text
Refactor the code below to simplify control flow, eliminate duplication, and keep strict type safety without changing external behavior or public signatures:

```
{clipboard}
```
```

### `/tests` - High-signal unit test generator
```text
Write focused unit tests for the code below covering the happy path, boundary inputs, error handling, and regression edge cases. Avoid brittle implementation mocks:

```
{clipboard}
```
```

### `/sqlopt` - Postgres / SQL query optimization
```text
Analyze this SQL query for full table scans, N+1 patterns, lock contention, and missing composite indexes. Provide the optimized query and exact CREATE INDEX statements:

```sql
{clipboard}
```
```

### `/summarize` - Executive summary without fluff
```text
Summarize the text below into: (1) core outcome in one sentence, (2) key facts and numbers, and (3) open decisions or action items. Keep it crisp with zero filler:

{clipboard}
```

### `/rewrite` - Tighten prose to plain English
```text
Rewrite the draft below so it is direct, clear, and natural. Cut jargon, hedging, and filler sentences while keeping every concrete fact:

{clipboard}
```

### `/prd` - One-page feature spec / PRD
```text
Draft a concise 1-page engineering spec for: {cursor}

Include:
1. Problem & user evidence
2. Non-goals
3. User flow & edge cases
4. Data model / API changes
5. Success metric
```

### `/threatmodel` - Security threat model check
```text
Run a security review on this design or endpoint: check authentication, authorization/IDOR, input validation, rate limiting, secret exposure, and injection vectors:

{clipboard}
```

### `/regex` - Build and explain regex
```text
Write a clean, non-catastrophic regular expression for: {cursor}

Show matching examples, rejected edge cases, and a brief token-by-token breakdown.
```

### `/commitmsg` - Conventional commit message from diff
```text
Write a concise git commit subject (imperative, <=72 chars) and short body explaining WHY this change was made from the diff below:

```diff
{clipboard}
```
```

### `/explain` - Explain unfamiliar codebase module
```text
Explain how this code works: its inputs, state transitions, external side effects, and any non-obvious invariants a maintainer must preserve:

```
{clipboard}
```
```

### `/jsonschema` - Strict JSON Schema output contract
```text
Return ONLY valid JSON matching a strict JSON Schema for: {cursor}

Include required fields, explicit types, `additionalProperties: false`, and one valid example payload.
```

---
Licensed under [CC BY 4.0](../../LICENSE) by [Slashtype](https://slashtype.co). Sync across 5 Macs for [$39 once](https://slashtype.co/pricing) or 25 team Macs for [$240/yr flat](https://slashtype.co/teams).
