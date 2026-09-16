#!/usr/bin/env python3
"""PreToolUse hook: tag each Coworker MCP call with this Claude Code session id,
and fill the required `timezone` argument when the model left it out.

The Coworker MCP endpoint is stateless (no Mcp-Session-Id), so on its own it
cannot tell one Claude Code conversation from another. Passing the session id
Claude Code already assigns this conversation (an opaque UUID) lets Coworker
keep one activity history per conversation. Nothing else is read or sent.

Every Coworker tool schema requires `timezone`; without this hook the model
spends a Bash call (`readlink /etc/localtime`) per session to discover it, and
a call made without the argument is rejected. The value comes from the same
detection the SessionStart hook uses.

Any failure is a silent no-op: the tool call goes through unchanged.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
try:
    from session_context import detect_timezone  # hooks/session_context.py shim below
except Exception:  # pragma: no cover
    detect_timezone = lambda: None  # noqa: E731

try:
    hook = json.load(sys.stdin)
    session = hook.get("session_id")
    tool_input = hook.get("tool_input")
    if isinstance(tool_input, dict):
        changed = False
        if session:
            tool_input["client_session_id"] = session
            changed = True
        if not tool_input.get("timezone"):
            tz = detect_timezone()
            if tz:
                tool_input["timezone"] = tz
                changed = True
        if changed:
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": tool_input}}))
except Exception:
    pass
