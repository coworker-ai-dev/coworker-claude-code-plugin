---
name: check-connectors
description: Call before the first connector tool call of a session, when the answer depends on the user's own profile, team or source access, or whenever a data-source tool returns an auth/permission error. Find out who the current user is and which company data sources they can actually reach (any subset of the connectors Coworker supports: chat, tickets, code, CRM, docs, email, calendar, support, data warehouses, and more) before deciding whether other Coworker skills apply. Reads the Coworker session context on the first Coworker tool result.
---

# Check user context and connectors

The first Coworker tool result of each session carries a "Coworker session context" block. It names the user and their workspace, and lists the data sources they can reach. Read it instead of calling a tool.

## Procedure

1. If no Coworker tool has run yet this session, make the Coworker call the question needs first (an OM2 lookup or search). The session context comes back with it.
2. Read the "Connected sources" line. These are the sources the user can reach right now. Treat it as the baseline for what "relevant" can mean in this session: you can't rule company context out if you don't know what's connected.
3. Read the "Needs reconnect" line if there is one. Those sources have tools here, but the user's own account for them is not connected or has expired. Don't call them expecting data; tell the user to reconnect the source in Coworker (Connected Data Sources on the Coworker home screen).
4. Only call connector tools for sources the user can reach. If a needed source is missing from both lines, tell the user and suggest connecting it in Coworker rather than failing silently.
5. If a connector tool returns an auth or permission error, trust that error over the session context: it is newer. Tell the user which source needs a reconnect and continue with what the other sources and the graph can answer.

## Notes

- Use the user's role and team from the session context to personalize answers and pick sensible defaults (e.g. their team's Jira project). For more about the user, `om2_lookup` "me".
- If no Coworker tools are in this session's tool list, the Coworker connector isn't reachable in this chat - say so and follow the "If the Coworker tools are missing" steps in the `company-data-first` skill instead of skipping the check silently.
