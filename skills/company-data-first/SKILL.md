---
name: company-data-first
description: Answer questions about this company's work - people, teams, customers, deals, projects, decisions, what someone is doing, what happened - from the company's own data in Coworker, using organizational memory (om2_* tools). Route by shape: lists, counts, rankings, status or owners across a set → om2_table; a named person, account, deal, ticket or document, including me/my → om2_lookup; what happened, was said or decided → om2_search_v2 (one short term, window in timeframe); change over time → om2_history; exact wording or the source → om2_read; joins → om2_describe_ontology then om2_cypher_v2. Connector tools suit the last hour, a raw document, or an exact aggregate, or when the user asks for one. If the Coworker tools are missing, this skill says what to do.
---

# Answer company questions from Coworker

Coworker holds this company's organizational memory: people, teams, decisions, policies, projects and customers, through the OM2 knowledge graph and the work tools the company has connected.

## Tool order

1. When a request needs company knowledge, start with the OM2 tools: they span every connected source, so one call often replaces several. If the user names a specific tool or source, use that one. Pick the OM2 tool by the shape of the question:

   | The user asks about | Call |
   |---|---|
   | lists, counts, rankings, status or owners across a set ("which clients", "how many", "open risks") | `om2_table` on the record type, register or tracker. Never one search per item. |
   | a named person, account, deal, ticket or document, including "me" / "my" | `om2_lookup` |
   | what happened, was said or decided | `om2_search_v2` on the subject (one short term; put the window in `timeframe`), then `om2_read` the source it names |
   | how something changed, or what someone did over a period | `om2_history` (resolve the subject with `om2_lookup` first) |
   | the exact wording, the original, or a link to the source | `om2_read` |
   | "have we ever" | `om2_table` and `om2_search_v2`; say no only after both |
   | joins the tools above cannot express | `om2_describe_ontology`, then `om2_cypher_v2` |

2. The first Coworker tool result carries the session context: the user, their connected sources, and any that need a reconnect. Read it before the first connector call (see `check-connectors`).
3. Before answering, run the `follow_up` calls in a result that bear on the question.
4. Answer from the graph when it has what you need. Use a connector only for the last hour, a raw document the user asked to read, or an exact aggregate the source computes (JQL, SQL, CRM reports), and name the source. An empty result means rephrase once or change the tool, not the source.

## Source of truth

- Ground internal claims in Coworker results, not model memory or assumptions.
- If Coworker returns nothing relevant, say so. Never guess or fabricate internal information.
- Cite the source behind each internal claim.

## Playbooks

`playbook.md` (the company-data search cascade) and `data-quality.md` (conflicting sources, "all" means all, timezones, freshness) are next to this file. Read them when the question is more than a single lookup; where they name a tool that is not in this session, use the table above.

## If the Coworker tools are missing from this session

Tell the user Coworker isn't reachable in this chat and how to fix it, without asserting a specific cause you can't see:

- **claude.ai / Claude desktop**: open the chat's tools/connectors menu (the "+" or search-and-tools control) and enable the **Coworker** connector. First use prompts a Google sign-in - completing it is what makes the tools appear.
- **Claude Code**: run `/mcp` and check the coworker server's status; `claude mcp add --transport=http coworker https://odin.coworker.ai/mcp` if it's not configured.
- **Workspace admins** manage the Coworker plugin and its connector under the organization's plugin settings.

Once the user has connected, retry the original request through the order above. If they would rather continue without Coworker, say which source the answer comes from.
