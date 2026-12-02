---
name: who-is
description: Resolve people mentioned by name, email, role, or team reference to their real identity within the company — role, team, manager, peers, and recent work. Use whenever the user names or clearly refers to a person or team ('ask Sarah', 'who owns X', 'loop in the platform team', 'what is Tom working on') — not only when the ask is explicitly about identity. A question that merely *contains* a name (e.g. 'what's Tom working on') still needs this — don't substitute conversation_search or past-chat recall for resolving who the person actually is and pulling their current state from live sources. Calls the Coworker MCP `om2_lookup` tool.
---

# Who is this person

Use the Coworker MCP `om2_lookup` tool to map names, emails and handles to real people.

## Procedure

1. Call `om2_lookup` with the name, email or handle (`identifiers` takes up to 5 at once). `"me"` resolves to the person you're talking to.
2. If the result is `ambiguous`, pick the right candidate by type, source and recent activity and look it up again by its id. Never accept a weak match silently.
3. Use the canonical spelling it returns in every later call.
4. If the question is about what that person is *currently* doing, not just who they are, read the recent facts in the lookup; for anything older than 30 days or a set period, call `om2_history` with the person as `subject` and the window. Answering "what is X working on" from a summary of a past chat is treating stale conversation memory as current company state — avoid that.
5. For who to ask about a topic, `om2_search_v2` on the topic, then `om2_lookup` the owner.

## Notes

- Surface names that didn't resolve rather than guessing.
- Use the resolved email or role downstream (e.g. to scope a Slack or Jira search to the right person).
- If `om2_lookup` isn't in this session's tool list, don't guess identities from memory — tell the user Coworker isn't reachable and follow the "If the Coworker tools are missing" steps in the `company-data-first` skill.
