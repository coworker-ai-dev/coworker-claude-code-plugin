---
name: ask-company
description: Ground a work question in the company's own data through Coworker. Use when a question depends on, or plausibly depends on, this company's people, projects, customers, decisions or documents, even when it does not name an internal source. Not for clearly generic questions such as definitions, general advice, math, or anything with no tie to this company.
---

# Ask the company

When a question depends on internal company knowledge, ground the answer in the company's own data through Coworker, and use general knowledge or earlier chats as a supplement.

## The short version

1. Check Coworker first when the question touches the company. Pick the tool by question shape (the table in `company-data-first`): `om2_table` for lists, counts and "all / every", `om2_lookup` for a named person (or "me"), account, deal or document, `om2_search_v2` for "what happened / what was decided", `om2_history` for change over time.
2. Before the first connector call, read the session context on the first Coworker tool result: who the user is, their connected sources, and any that need a reconnect (see `check-connectors`).
3. If the first-pass check turns up nothing, say so explicitly rather than silently falling back to general knowledge — the user should know whether an answer is "no company context exists" versus "I didn't look."
4. If people are named, resolve them with `om2_lookup` (see `who-is`) in the same pass — don't answer "what is X working on" from memory of past chats alone.
5. Cite the source behind each claim.

## Judgment call: what counts as "clearly generic"

Skip the check only when the question has no plausible tie to this company — "what is 15% of 340," "explain the CAP theorem," "draft a generic cold email template." If the question names a person, project, tool, deadline, or decision — or uses a possessive ("my," "our," "the team's") — treat it as in-scope, even if it's phrased casually.

When genuinely torn: check. A miss costs one extra tool call. Skipping the check when context existed costs the user a wrong or stale answer they had no way to catch.

## The full procedure

The search order, fallbacks and when to stop are in `playbook.md` in the `company-data-first` skill. For conflicting sources, exhaustive lists, timezones and freshness, see `data-quality.md` next to it.

## If the Coworker tools aren't in this session

Tell the user Coworker isn't reachable in this chat and follow the "If the Coworker tools are missing" steps in the `company-data-first` skill (enable the Coworker connector in the chat's tools menu and complete the sign-in), then retry.
