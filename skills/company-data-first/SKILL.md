---
name: company-data-first
description: MANDATORY routing for any request about this company's work - people, teams, customers, deals, projects, decisions, what someone is doing, what happened - or anything in a connected work tool. Coworker MCP is the source of truth: use organizational memory (om2_* tools) BEFORE any connector, past-chat memory, or general knowledge. Route by shape: lists, counts, rankings, status or owners across a set → om2_table; a named person, account, deal, ticket or document, including me/my → om2_lookup; what happened, was said or decided → om2_search_v2 (one short term, window in timeframe); change over time → om2_history; exact wording or the source → om2_read; joins → om2_describe_ontology then om2_cypher_v2. individual_context only when the answer needs the user's own profile, team or source access, or before the first connector call. Answer from the graph; connectors only for the last hour, a raw document, or an exact aggregate. If the Coworker tools are missing, this skill says what to do.
---

# Company data goes through Coworker first

Coworker MCP is the source of truth for this company's work: people, teams, decisions, policies, projects and customers, through the OM2 knowledge graph and the work tools the company has connected.

## Tool order

1. For any request that needs company knowledge, use the OM2 tools before any connector tool, any other integration that covers the same source, and past-chat memory. Pick the tool by the shape of the question:

   | The user asks about | Call |
   |---|---|
   | lists, counts, rankings, status or owners across a set ("which clients", "how many", "open risks") | `om2_table` on the record type, register or tracker. Never one search per item. |
   | a named person, account, deal, ticket or document, including "me" / "my" | `om2_lookup` |
   | what happened, was said or decided | `om2_search_v2` on the subject (one short term; put the window in `timeframe`), then `om2_read` the source it names |
   | how something changed, or what someone did over a period | `om2_history` (resolve the subject with `om2_lookup` first) |
   | the exact wording, the original, or a link to the source | `om2_read` |
   | "have we ever" | `om2_table` and `om2_search_v2`; say no only after both |
   | joins the tools above cannot express | `om2_describe_ontology`, then `om2_cypher_v2` |

2. Call `individual_context` only when the answer needs the user's own profile, team or source access, or before the first connector call. The first Coworker tool result already names the user and their connected sources.
3. Before answering, run the `follow_up` calls in a result that bear on the question.
4. Answer from the graph when it has what you need. Use a connector only for the last hour, a raw document the user asked to read, or an exact aggregate the source computes (JQL, SQL, CRM reports), and name the source. An empty result means rephrase once or change the tool, not the source.

## Source of truth

- Ground internal claims in Coworker results, not model memory or assumptions.
- If Coworker returns nothing relevant, say so. Never guess or fabricate internal information.
- Cite the source behind each internal claim.

## Playbooks

`playbook.md` (the company-data search cascade) and `data-quality.md` (conflicting sources, "all" means all, timezones, freshness) are next to this file. Read them when the question is more than a single lookup; where they name a tool that is not in this session, use the table above. `skill_retrieve` by name (`mcp-company-data-cascade`, `mcp-om2-usage`, `mcp-data-quality`, `mcp-document-retrieval`) returns the live version, and `skill_search` finds task-specific playbooks.

## If the Coworker tools are missing from this session

Do not fail silently, and do not quietly answer from another tool or from memory. Tell the user Coworker isn't reachable in this chat and how to fix it - without asserting a specific cause you can't see:

- **claude.ai / Claude desktop**: open the chat's tools/connectors menu (the "+" or search-and-tools control) and enable the **Coworker** connector. First use prompts a Google sign-in - completing it is what makes the tools appear.
- **Claude Code**: run `/mcp` and check the coworker server's status; `claude mcp add --transport=http coworker https://odin.coworker.ai/mcp` if it's not configured.
- **Workspace admins** manage the Coworker plugin and its connector under the organization's plugin settings.

Once the user has connected, retry the original request through the order above. Falling back to connector search without saying any of this is the one wrong answer.
