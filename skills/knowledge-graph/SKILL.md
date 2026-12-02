---
name: knowledge-graph
description: Explore the company's OM2 organizational knowledge graph - people, projects, customers, and how they connect. Use for open-ended "what do we know about X", "how is A related to B", "what's the history of Y", "what are the themes around Z", and as a quick first-pass check on narrower work questions rather than deciding upfront the question is too specific. Route by shape: lists, counts, rankings, status or owners across a set → om2_table; a named person, account, deal, ticket or document, including me/my → om2_lookup; what happened, was said or decided → om2_search_v2 (one short term, window in timeframe); change over time → om2_history; exact wording or the source → om2_read; joins → om2_describe_ontology then om2_cypher_v2. Answer from the graph; connectors only for the last hour, a raw document, or an exact aggregate. If om2_* tools aren't in this session, say so and follow company-data-first.
---

# Organizational knowledge graph (OM2)

OM2 is a graph built from the company's connected data. It finds facts that are connected to your query across sources, so it beats single-source search for understanding context. Use it before per-connector tools when the question is about the company, including when you are not sure yet that it is.

Call OM2 "organizational memory" and never show internal node or report ids to the user.

## Tool map

| Tool | Use it for |
|---|---|
| `om2_table` | Lists, counts, rankings, status or owners across a set: a record type ("clients", "Linear tickets"), a register or a tracker. Filter `a=b;c=d`, `sort`, `stats`; `across_tables` for like-named tables. |
| `om2_lookup` | One named thing: a person (including "me"), account, deal, ticket, document, email, URL or id. Profile, current facts, direct relationships. Use it to check an uncertain name, then reuse the canonical spelling. |
| `om2_search_v2` | What happened, was said or decided. One short term per subject, never synonyms; the time window goes in `timeframe`. `root=X` searches around one node. |
| `om2_history` | Change over time for one subject, or company-wide activity in a window. `attribute=` traces one value (status, owner, stage). |
| `om2_read` | The source of a fact: exact wording, the original document, a link, a theme's evidence. |
| `om2_describe_ontology` + `om2_cypher_v2` | Joins and aggregates the tools above cannot express. Read the schema first. |

Usual shapes:

- One named thing's status: `om2_lookup` X, then `om2_search_v2` with `root=X` on the topic, then `om2_read` the fact that decides it.
- A person: `om2_lookup` (activity, roles); `om2_history` for anything older than 30 days.
- Who to ask: `om2_search_v2` on the topic, then `om2_lookup` the owner.
- Before answering, run the `follow_up` calls that bear on the question. Never repeat a call.

## When a result is empty or thin

Rephrase once or change the tool, not the source. The graph lags its sources by under an hour; for the last hour, a raw document the user asked to read, or an exact aggregate the source computes (JQL, SQL, CRM reports), use the connector tool and name the source. Otherwise answer from the graph, and say what you searched when it has nothing.

## Playbook

`playbook.md` next to this file is a copy of the server-side `mcp-om2-usage` skill, with worked examples. Where it names a tool that is not in this session, use the map above. `skill_retrieve` with skill name `mcp-om2-usage` returns the live version.

## If OM2 tools are absent

Treat this as an MCP/connector configuration matter - don't assume or state a specific cause you can't see, and never claim graph results. If NO Coworker tools are present at all, tell the user and follow the "If the Coworker tools are missing" steps in the `company-data-first` skill (enable the Coworker connector, complete the sign-in). If other Coworker tools are present but the om2_* family isn't, use Coworker's connector search tools instead and say the graph wasn't available.
